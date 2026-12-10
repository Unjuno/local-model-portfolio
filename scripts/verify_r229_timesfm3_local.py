"""Read-only TimesFM 3.0 identity preflight; never imports model code."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re


def verify_files(root, entries):
    """Return failures for missing, ambiguous, or nonidentical reference files."""
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("root must be a directory")
    errors, seen = [], set()
    for entry in entries:
        name = entry['path']
        path = PurePosixPath(name)
        key = name.casefold()
        if (not name or path.is_absolute() or name != path.as_posix()
                or any(p in ('..', '.') or ':' in p or p.endswith((' ', '.'))
                       for p in path.parts) or '\\' in name or key in seen):
            errors.append(f"{name}: invalid or duplicate path")
            continue
        seen.add(key)
        p = root
        try:
            for part in path.parts:
                p = p / part
                if p.is_symlink() or getattr(p, 'is_junction', lambda: False)():
                    raise ValueError('link or junction')
            if not p.is_file() or not p.resolve(strict=True).is_relative_to(root):
                raise ValueError('missing or outside root')
            size = entry['bytes']
            if type(size) is not int or size < 0 or p.stat().st_size != size:
                raise ValueError('size mismatch')
            expected_sha = entry.get('sha256')
            expected_git = entry.get('git_blob_sha1')
            if expected_sha is not None and not re.fullmatch('[0-9a-f]{64}', expected_sha):
                raise ValueError('invalid sha256')
            if expected_git is not None and not re.fullmatch('[0-9a-f]{40}', expected_git):
                raise ValueError('invalid git blob')
            if not expected_sha and not expected_git:
                raise ValueError('missing identity')
            # An LFS pointer's Git SHA is not the Git hash of its weight payload.
            verify_git = expected_git and not entry.get('lfs_payload', False)
            if not expected_sha and not verify_git:
                raise ValueError('missing payload identity')
            sha = hashlib.sha256()
            git = hashlib.sha1(f'blob {size}\0'.encode())
            count = 0
            with p.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    count += len(chunk)
                    sha.update(chunk)
                    if verify_git:
                        git.update(chunk)
            if count != size or (expected_sha and sha.hexdigest() != expected_sha):
                raise ValueError('payload hash mismatch')
            if verify_git and git.hexdigest() != expected_git:
                raise ValueError('git blob mismatch')
        except (OSError, ValueError) as exc:
            errors.append(f'{name}: {exc}')
    return errors


def check_manifest(data):
    """Check only the bounded, non-authorizing R229 reference schema."""
    if data['repo_id'] != 'google/timesfm-3.0-pytorch':
        raise ValueError('unexpected model')
    if data['model_revision'] != '297aa8f81ab7e152fa70c00de64e2da596d50572':
        raise ValueError('unexpected model revision')
    if data['code_revision'] != '331c6d33cb1ac2611de3056d0ac7164aab6301eb':
        raise ValueError('unexpected code revision')
    for key in ('download_approved', 'approval_ready', 'complete_manifest',
                'owner_local_hash_verified', 'offline_restore_verified'):
        if data.get(key) is not False:
            raise ValueError(f'non-authorizing reference required: {key}')
    model = data['model_files']
    code = data['code_files']
    if {x['path'] for x in model} != {'.gitattributes', 'LICENSE', 'README.md',
                                      'config.json', 'model.safetensors'}:
        raise ValueError('model scope mismatch')
    for entries, count, size in ((model, 5, 1322910491), (code, 19, 158898)):
        if len(entries) != count or len({x['path'] for x in entries}) != count:
            raise ValueError('file count or duplicate mismatch')
        if any(type(x['bytes']) is not int or x['bytes'] < 0 for x in entries):
            raise ValueError('invalid reference size')
        if sum(x['bytes'] for x in entries) != size:
            raise ValueError('reference byte sum mismatch')
    if next(x for x in model if x['path'] == 'model.safetensors')['sha256'] != 'a7592b0a8432baee54483254e5647856911ce69e09d09a9bb65904b2d98f17da':
        raise ValueError('unexpected weight identity')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--model-dir', type=Path, required=True)
    parser.add_argument('--code-dir', type=Path, required=True)
    parser.add_argument('--wheel-dir', type=Path)
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text(encoding='utf-8'))
    check_manifest(data)
    errors = verify_files(args.model_dir, data['model_files'])
    errors += verify_files(args.code_dir, data['code_files'])
    if args.wheel_dir is not None:
        errors += verify_files(args.wheel_dir, data['direct_wheel_references'])
    print(json.dumps({'identity_preflight': 'FAIL' if errors else 'PASS',
                      'errors': errors, 'direct_wheels_checked': args.wheel_dir is not None,
                      'complete_runtime_verified': False, 'offline_restore_verified': False,
                      'approval_ready': False}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())

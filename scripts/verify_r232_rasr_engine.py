"""Read-only identity check of R232 engine dependency files; no model execution."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def verify(root, entries):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError('root must be a real directory')
    results = []
    for entry in entries:
        rel = PurePosixPath(entry['path'])
        if rel.is_absolute() or '..' in rel.parts or '\\' in entry['path'] or ':' in entry['path']:
            raise ValueError('unsafe relative path')
        path = root
        for component in rel.parts:
            path = path / component
            if path.is_symlink():
                raise ValueError('symlink rejected')
        if not path.is_file() or path.stat().st_size != entry['bytes']:
            results.append((entry['path'], False))
            continue
        if entry.get('sha256'):
            h = hashlib.sha256()
            expected = entry['sha256']
        elif entry.get('git_blob_sha1'):
            h = hashlib.sha1()
            h.update(f"blob {entry['bytes']}\0".encode())
            expected = entry['git_blob_sha1']
        else:
            raise ValueError('missing content identity')
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1048576), b''):
                h.update(block)
        results.append((entry['path'], h.hexdigest() == expected))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='local copy of fixed dataset tree')
    parser.add_argument('--manifest', type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text(encoding='utf-8'))
    entries = data['engine']['required_files'] + data['engine']['provenance_files']
    if len(entries) != 4 or sum(e['bytes'] for e in entries) != 23240498:
        raise ValueError('unexpected R232 scope')
    results = verify(args.root, entries)
    print(json.dumps({'results': results, 'all_match': all(ok for _, ok in results), 'offline_model_tested': False}))
    return 0 if all(ok for _, ok in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())

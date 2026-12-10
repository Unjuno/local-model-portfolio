import hashlib
import tempfile
import unittest
from pathlib import Path
from scripts.verify_r229_timesfm3_local import verify_files


class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.payload = b'abc'
        (self.root / 'model.safetensors').write_bytes(self.payload)
        self.entry = {'path': 'model.safetensors', 'bytes': 3,
                      'sha256': hashlib.sha256(self.payload).hexdigest()}

    def test_payload(self):
        self.assertEqual(verify_files(self.root, [self.entry]), [])

    def test_same_size_tampering(self):
        (self.root / self.entry['path']).write_bytes(b'abd')
        self.assertTrue(verify_files(self.root, [self.entry]))

    def test_missing(self):
        (self.root / self.entry['path']).unlink()
        self.assertTrue(verify_files(self.root, [self.entry]))

    def test_unknown_size(self):
        self.assertTrue(verify_files(self.root, [dict(self.entry, bytes=None)]))

    def test_lfs_pointer_not_payload(self):
        row = dict(self.entry, git_blob_sha1='1' * 40, lfs_payload=True)
        self.assertEqual(verify_files(self.root, [row]), [])
        self.assertTrue(verify_files(self.root, [dict(row, sha256=None)]))

    def test_git_blob(self):
        git = hashlib.sha1(b'blob 3\0abc').hexdigest()
        row = dict(self.entry, sha256=None, git_blob_sha1=git)
        self.assertEqual(verify_files(self.root, [row]), [])
        self.assertTrue(verify_files(self.root, [dict(row, git_blob_sha1='0' * 40)]))

    def test_escape_and_duplicate(self):
        self.assertTrue(verify_files(self.root, [dict(self.entry, path='../x')]))
        self.assertTrue(verify_files(self.root, [self.entry, self.entry]))

    def test_link(self):
        link = self.root / 'link'
        try:
            link.symlink_to(self.root / self.entry['path'])
        except OSError:
            self.skipTest('symlink unavailable')
        self.assertTrue(verify_files(self.root, [dict(self.entry, path='link')]))


if __name__ == '__main__':
    unittest.main()

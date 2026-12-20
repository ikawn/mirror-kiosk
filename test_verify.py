import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from verify import verify


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.apk = Path(folder.name) / 'mirror.apk'
        self.apk.write_bytes(b'synthetic')
        self.sums = self.apk.with_name('SHA256SUMS')
        self.sums.write_text(hashlib.sha256(b'synthetic').hexdigest() + '  mirror.apk\n')
        self.allowed = self.apk.with_name('allowed')
        self.allowed.write_text('a' * 64)
        self.cert = 'Signer #1 certificate SHA-256 digest: ' + 'a' * 64
        self.package = "package: name='com.ikawn.mirror' versionCode='8'"

    def check(self):
        return verify(self.apk, self.sums, self.allowed,
                      lambda tool, *_: self.cert if tool == 'apksigner' else self.package)

    def test_approved(self):
        self.assertEqual(self.check(), '8')

    def test_modified(self):
        self.apk.write_bytes(b'changed')
        self.assertRaises(ValueError, self.check)

    def test_unknown_signer(self):
        self.allowed.write_text('')
        self.assertRaises(ValueError, self.check)

    def test_wrong_app(self):
        self.package = self.package.replace('mirror', 'partner')
        self.assertRaises(ValueError, self.check)

    def test_debuggable(self):
        self.package += '\napplication-debuggable'
        self.assertRaises(ValueError, self.check)

    def test_debug_cert(self):
        self.cert += '\nCN=Android Debug'
        self.assertRaises(ValueError, self.check)

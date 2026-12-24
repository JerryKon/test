import unittest


class PackageTest(unittest.TestCase):
    def test_import(self):
        import jk_coding

        self.assertEqual(jk_coding.__name__, "jk_coding")

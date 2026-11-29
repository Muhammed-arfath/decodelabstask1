import unittest
from password_checker import assess_password

class PasswordCheckerTests(unittest.TestCase):
    def test_short_password_is_weak(self):
        self.assertEqual(assess_password("Ab1!")["level"], "WEAK")
    def test_missing_symbol_is_not_strong(self):
        self.assertEqual(assess_password("Summer2026")["level"], "MEDIUM")
    def test_varied_password_is_strong(self):
        self.assertEqual(assess_password("River!Stone82")["level"], "STRONG")
    def test_common_password_is_weak(self):
        self.assertEqual(assess_password("password123")["level"], "WEAK")

if __name__ == "__main__":
    unittest.main()

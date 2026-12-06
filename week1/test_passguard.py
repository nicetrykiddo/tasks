import unittest
from passguard import assess_password, check_length, check_symbols


class PassGuardTests(unittest.TestCase):
    def test_length(self):
        self.assertEqual(check_length('abc'), 0)
        self.assertEqual(check_length('abcdefgh'), 1)
        self.assertEqual(check_length('a' * 15), 2)

    def test_weak(self):
        self.assertEqual(assess_password('abc123')[:2], (0, 'Weak'))

    def test_medium(self):
        self.assertEqual(assess_password('Maple2026!')[1], 'Medium')

    def test_strong(self):
        self.assertEqual(assess_password('Cedar!Orbit7_Mango')[:2], (6, 'Strong'))

    def test_missing_rules(self):
        _, _, tips = assess_password('abc')
        self.assertEqual(len(tips), 4)
        self.assertTrue(any('uppercase' in tip for tip in tips))
        self.assertTrue(any('digit' in tip for tip in tips))
        self.assertTrue(any('symbol' in tip for tip in tips))
        self.assertTrue(any('15 characters' in tip for tip in tips))

    def test_common_case_insensitive(self):
        self.assertEqual(assess_password('Password123!')[1], 'Weak')

    def test_spaces_not_symbols(self):
        self.assertEqual(check_symbols('a b'), 0)


if __name__ == '__main__':
    unittest.main()

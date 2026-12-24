import unittest

from status_checker import CheckResult, format_result, normalize_url


class NormalizeUrlTest(unittest.TestCase):
    def test_adds_https(self):
        self.assertEqual(normalize_url("example.com"), "https://example.com")

    def test_keeps_scheme(self):
        self.assertEqual(normalize_url("http://example.com"), "http://example.com")

    def test_empty_url(self):
        with self.assertRaises(ValueError):
            normalize_url("  ")


class FormatResultTest(unittest.TestCase):
    def test_ok_line(self):
        line = format_result(CheckResult("https://example.com", True, 200, 123))
        self.assertIn("[OK  ] 200", line)
        self.assertIn("https://example.com", line)

    def test_fail_line(self):
        line = format_result(
            CheckResult("https://example.com", False, 502, 50, "Bad Gateway")
        )
        self.assertIn("[FAIL] 502", line)
        self.assertIn("Bad Gateway", line)


if __name__ == "__main__":
    unittest.main()

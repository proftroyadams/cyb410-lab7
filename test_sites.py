import unittest

from sites import load_sites, normalize


class TestSites(unittest.TestCase):
    def test_plain_name(self):
        self.assertEqual(normalize(" Example.ORG. "), "example.org")

    def test_accented_name(self):
        self.assertEqual(normalize("bücher.example"), "xn--bcher-kva.example")

    def test_refuses_empty_and_long_names(self):
        for bad in ("", "a" * 254, "two words.org"):
            with self.assertRaises(ValueError):
                normalize(bad)

    def test_load_removes_repeats(self):
        self.assertEqual(load_sites('["b.org", "a.org", "B.org"]'), ["a.org", "b.org"])


if __name__ == "__main__":
    unittest.main()

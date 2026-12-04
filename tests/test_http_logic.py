import unittest
from urllib.parse import parse_qs


class TestHttpLogic(unittest.TestCase):
    def test_parse_add_params(self):
        qs = parse_qs("a=2&b=3")
        a = float(qs["a"][0])
        b = float(qs["b"][0])
        self.assertEqual(a + b, 42)

    def test_invalid_params(self):
        qs = parse_qs("a=abc&b=3")
        with self.assertRaises(ValueError):
            float(qs["a"][0])


if __name__ == "__main__":
    unittest.main()

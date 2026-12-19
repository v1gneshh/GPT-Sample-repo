import unittest

from hello import greet


class TestGreeting(unittest.TestCase):
    def test_greet_returns_name(self):
        self.assertEqual(greet("Vignesh"), "Hello, Vignesh!")


if __name__ == "__main__":
    unittest.main()

import unittest
from pathlib import Path


# --- The code ---

def add(a, b):
    return a + b


def greeting(name):
    return f"Hello, {name}!"


# --- The tests ---

class TestCode(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_greeting(self):
        self.assertEqual(greeting("Ali"), "Hello, Ali!")

    def test_page_has_heading(self):
        html = Path("site/index.html").read_text()
        self.assertIn("<h1>", html)


if __name__ == "__main__":
    unittest.main()

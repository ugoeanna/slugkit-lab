import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from slugkit import slugify

class Basic(unittest.TestCase):
    def test_hello(self): self.assertEqual(slugify("Hello World"), "hello-world")
    def test_trim(self): self.assertEqual(slugify("  Hi!  "), "hi")
if __name__ == "__main__":
    unittest.main()

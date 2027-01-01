import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("Click me", TextType.LINK, "https://example.com")
        node2 = TextNode("Click me", TextType.LINK, "https://example.com")
        self.assertEqual(node, node2)

    def test_url_defaults_to_none(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertIsNone(node.url)

    def test_not_eq_different_url(self):
        node = TextNode("Click me", TextType.LINK, "https://example.com")
        node2 = TextNode("Click me", TextType.LINK)
        self.assertNotEqual(node, node2)

    def test_type_italic(self):
        node = TextNode("I'm in ITALICS", TextType.ITALIC)
        node2 = TextNode("I'm in ITALICS", TextType.ITALIC)
        self.assertEqual(node, node2)

    def test_type_none_test(self): # assert that is true because 
        node = TextNode("URL to NONE", TextType.ITALIC, URL=None)
        node2 = TextNode("URL to NONE", TextType.ITALIC, URL=None)
        self.assertEqual(node, node2)

    def test_URL_equality(self): # assert that is true because the nodes are not equal
        node = TextNode("URL to NONE", TextType.ITALIC)
        node2 = TextNode("URL to NONE", TextType.ITALIC, URL=None)
        self.assertEqual(node, node2)

    def test_different_type(self): # True if the types are different
        node = TextNode("Lorem ipsum", TextType.BOLD)
        node2 = TextNode("Lorem ipsum", TextType.ITALIC)
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_link(self):
        node = TextNode("boot.dev", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node.text, "boot.dev")
        self.assertEqual(node.text_type, TextType.LINK)
        self.assertEqual(node.url, "https://www.boot.dev")
        self.assertFalse(node.url is None)

    def test_repr(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(repr(node), "TextNode(This is a text node, **Bold text**, None)")

    def test_repr_link(self):
        node = TextNode("boot.dev", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(repr(node), "TextNode(boot.dev, [anchor text](url), https://www.boot.dev)")

    def test_neq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_neq_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "https://www.example.com/image.png")
        node2 = TextNode("This is a text node", TextType.IMAGE, "https://www.example.com/image2.png")
        self.assertNotEqual(node, node2)

    def test_image(self):
        node = TextNode("This is an image", TextType.IMAGE, "https://www.example.com/image.png")
        self.assertEqual(node.text, "This is an image")
        self.assertEqual(node.text_type, TextType.IMAGE)
        self.assertEqual(node.url, "https://www.example.com/image.png")
        self.assertFalse(node.url is None)

    def test_text_to_html(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold_to_html(self):
        node = TextNode("This is in bold", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is in bold")
        self.assertEqual(html_node.props, None)
    
    def test_code_to_html(self):
        node = TextNode("./test.sh", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "./test.sh")
        self.assertEqual(html_node.props, None)

    def test_image_to_html(self):
        node = TextNode("Cats on Bikes", TextType.IMAGE, "https://www.example.com/catsonbikes.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, None)
        self.assertEqual(html_node.props, {
            'href': "https://www.example.com/catsonbikes.png",
            "alt": "Cats on Bikes",
        })



if __name__ == "__main__":
    unittest.main()
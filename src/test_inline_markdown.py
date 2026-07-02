import unittest
from inline_markdown import text_to_textnode, split_nodes_delimiter, split_nodes_image, split_nodes_link
from textnode import TextType, TextNode

class TestInlineMarkdown(unittest.TestCase):
    def test_text_to_textnode_just_text(self):
        textstring = "This is just a string"
        parsed = text_to_textnode(textstring)
        self.assertEqual([TextNode(textstring, TextType.TEXT)], parsed)

    def test_text_to_textnode_just_bold(self):
        textstring = "This string **has some bold text**"
        parsed = text_to_textnode(textstring)
        self.assertEqual(
            [
                TextNode("This string ", TextType.TEXT),
                TextNode("has some bold text", TextType.BOLD),
            ], 
        parsed,
        )

    def test_ttt_italic_bold(self):
        textstring = "_Italic_ strings are **bold** innit"
        parsed = text_to_textnode(textstring)
        self.assertEqual(
            [
                TextNode("Italic", TextType.ITALIC),
                TextNode(" strings are ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" innit", TextType.TEXT)
            ],
            parsed,
        )
    
    def test_ttt_link_bold_link(self):
        textstring = "[link1](www.link1.com) **goes to **[link2](www.link2.com) "
        parsed = text_to_textnode(textstring)
        self.assertEqual(
            [
                TextNode("link1", TextType.LINK, "www.link1.com"),
                TextNode(" ", TextType.TEXT),
                TextNode("goes to ", TextType.BOLD),
                TextNode("link2", TextType.LINK, "www.link2.com"),
                TextNode(" ", TextType.TEXT),
            ],
            parsed,
        )

    def test_ttt_missing_closing_bold(self):
        with self.assertRaises(ValueError):
            textstring = "**bold text needs a closer"
            text_to_textnode(textstring)

    def test_ttt_missing_closing_italic_italic(self):
        with self.assertRaises(ValueError):
            textstring = "_italic text_also needs a closer_"
            text_to_textnode(textstring)

    def test_ttt_one_each(self):
        textstring = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        parsed = text_to_textnode(textstring)
        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            parsed,
        )
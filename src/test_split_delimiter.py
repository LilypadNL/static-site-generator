import unittest
from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
from split_delimiter import split_nodes_delimiter

class TestSplit_Delimiter(unittest.TestCase):
    def test_nontext(self):
        node = TextNode("this is an image", TextType.IMAGE)
        output = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(output, [node])

    def test_missing_closer(self):
        with self.assertRaises(ValueError):
            node = TextNode("this image has **bold text", TextType.TEXT)
            output = split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_bold(self):
        node = [TextNode("This text has **bold** in it", TextType.TEXT)]
        output = split_nodes_delimiter(node, "**", TextType.BOLD)
        expected = []
        expected.append(TextNode("This text has ", TextType.TEXT))
        expected.append(TextNode("bold", TextType.BOLD))
        expected.append(TextNode(" in it", TextType.TEXT))
        self.assertEqual(output, expected)

    def test_two_inline_bold_edgecase(self):
        node = [TextNode("This test **has two** inline **bold texts**", TextType.TEXT)]
        output = split_nodes_delimiter(node, "**", TextType.BOLD)
        expected = []
        expected.append(TextNode("This test ", TextType.TEXT))
        expected.append(TextNode("has two", TextType.BOLD))
        expected.append(TextNode(" inline ", TextType.TEXT))
        expected.append(TextNode("bold texts", TextType.BOLD))
        self.assertEqual(output, expected)

    def test_two_nodes(self):
        node1 = TextNode("This is_ the first _of the tests", TextType.TEXT)
        node2 = TextNode("And this _is the_ second", TextType.TEXT)
        output = split_nodes_delimiter([node1, node2], "_", TextType.ITALIC)
        expected = []
        expected.append(TextNode("This is", TextType.TEXT))
        expected.append(TextNode(" the first ", TextType.ITALIC))
        expected.append(TextNode("of the tests", TextType.TEXT))
        expected.append(TextNode("And this ", TextType.TEXT))
        expected.append(TextNode("is the", TextType.ITALIC))
        expected.append(TextNode(" second", TextType.TEXT))
        self.assertEqual(output, expected)

    def test_delimiter_missing(self):
        node = TextNode("No delimiters here!", TextType.TEXT)
        output = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [node]
        self.assertEqual(output, expected)

    def test_two_splits(self):
        node = [TextNode("First a **bold** split, and then a `code` one", TextType.TEXT)]
        output = split_nodes_delimiter(node, "**", TextType.BOLD)
        output = split_nodes_delimiter(output, "`", TextType.CODE)
        expected = []
        expected.append(TextNode("First a ", TextType.TEXT))
        expected.append(TextNode("bold", TextType.BOLD))
        expected.append(TextNode(" split, and then a ", TextType.TEXT))
        expected.append(TextNode("code", TextType.CODE))
        expected.append(TextNode(" one", TextType.TEXT))
        self.assertEqual(output, expected)






            

            
            





if __name__ == "__main__":
    unittest.main()
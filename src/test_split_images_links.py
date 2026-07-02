import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_image, split_nodes_link

class TestSplitImagesLinks(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )
    
    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https://www.bootdev.com/dashboard) and another [second link](https://www.google.com) like this",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.bootdev.com/dashboard"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://www.google.com"),
                TextNode(" like this", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_open_parenthesis(self):
        node = [TextNode("This [link](https://www.bootdev.com/dashboard doesn't have a closed parenthesis", TextType.TEXT)]
        new_nodes = split_nodes_link(node)
        self.assertListEqual(
            [TextNode("This [link](https://www.bootdev.com/dashboard doesn't have a closed parenthesis", TextType.TEXT)],
            new_nodes,
        ) 

    def test_split_images_open_parenthesis(self):
        node = [TextNode("This ![image](https://www.example.com/picture1 doesn't have a closed parenthesis", TextType.TEXT)]
        new_nodes = split_nodes_image(node)
        self.assertListEqual(
            [TextNode("This ![image](https://www.example.com/picture1 doesn't have a closed parenthesis", TextType.TEXT)],
            new_nodes,
        )

                             
    def test_split_links_no_open_text(self):
        node = [TextNode("[start here](https://www.youtube.com) is a link that starts immediately", TextType.TEXT)]
        new_nodes = split_nodes_link(node)
        self.assertListEqual(
            [
                TextNode("start here", TextType.LINK, "https://www.youtube.com"),
                TextNode(" is a link that starts immediately", TextType.TEXT),
            ],
            new_nodes,
        )
    
    def test_split_links_with_an_image(self):
        node = [TextNode("This is an image ![image](https://www.example.com/image1), not a link [link](https://www.youtube.com)", TextType.TEXT)]
        new_nodes = split_nodes_link(node)
        self.assertListEqual(
            [
                TextNode("This is an image ![image](https://www.example.com/image1), not a link ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.youtube.com")

            ],
            new_nodes,
        )
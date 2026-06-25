import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("div", "This is a div", None, {'class': "container"})
        node2 = HTMLNode("div", "This is a div", None, {'class': "container"})
        self.assertEqual(node, node2)

    def test_repr(self):
        node = HTMLNode("div", "This is a div", None, {"class": "container"})
        self.assertEqual(repr(node), "HTMLNode(tag: div, value: This is a div, children: None, props: {'class': 'container'})")

    def test_to_html_error_raised(self):
        with self.assertRaises(NotImplementedError):
            node = HTMLNode("div", "This is a div", None, {"class": "container"})
            node.to_html()

    def test_props_to_html_no_props(self):
        node = HTMLNode("p", "this is a paragraph", None, None)
        self.assertEqual(node.props_to_html(), "")
    
    def test_props_to_html_with_props(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode("a", "This is an image", None, props)
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "This is boot.dev!", {"href": "https://www.boot.dev"})
        self.assertEqual(node.to_html(), "<a href=\"https://www.boot.dev\">This is boot.dev!</a>")

    def test_leaf_to_html_div(self):
        node = LeafNode("div", "This div has a class", {"class": "container"})
        self.assertEqual(node.to_html(), "<div class=\"container\">This div has a class</div>")

    def test_leaf_to_html_value_None(self):
        with self.assertRaises(ValueError):
            node = LeafNode("div", None)
            node.to_html()
    
    def test_leaf_to_html_tag_None(self):
        node = LeafNode(None, "This node has no tag")
        self.assertEqual(node.to_html(), "This node has no tag")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_to_html_with_mult_children(self):
        child_node1 = LeafNode("span", "child1")
        child_node2 = LeafNode("b", "child2")
        child_node3 = LeafNode("i", "child3")
        parent_node = ParentNode("div", [child_node1, child_node2, child_node3])
        self.assertEqual(parent_node.to_html(), "<div><span>child1</span><b>child2</b><i>child3</i></div>")

    def test_to_html_with_mult_grandchildren(self):
        grandchild_node1 = LeafNode("b", "grandchild1")
        grandchild_node2 = LeafNode("i", "grandchild2") 
        child_node1 = ParentNode("span", [grandchild_node2])
        child_node2 = ParentNode("div", [grandchild_node1, grandchild_node2])
        parent_node = ParentNode("div", [child_node1, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span><i>grandchild2</i></span><div><b>grandchild1</b><i>grandchild2</i></div></div>")

    def test_to_html_with_children_and_props(self):
        child_node = LeafNode("a", "google", {"href": "https://www.google.com"})
        parent_node = ParentNode("div", [child_node], {"class": "container"})
        self.assertEqual(parent_node.to_html(), "<div class=\"container\"><a href=\"https://www.google.com\">google</a></div>")
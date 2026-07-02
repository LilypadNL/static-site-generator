import unittest
from capture_regex import extract_markdown_images, extract_markdown_links

class TestCaptureRegex(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.bootdev.com/dashboard)"
        )
        self.assertEqual([("link", "https://www.bootdev.com/dashboard")], matches)

    def test_extract_markdown_image_on_link(self):
        matches = extract_markdown_images(
            "This is text with a [link](https://www.bootdev.com/dashboard)"
        )
        self.assertEqual([], matches)

    def test_extract_markdown_link_on_image(self):
        matches = extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual([], matches)

    def test_extract_markdown_link_on_text(self):
        matches = extract_markdown_links("Hello World!")
        self.assertEqual([], matches)

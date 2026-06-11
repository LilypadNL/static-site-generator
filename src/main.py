from textnode import TextNode, TextType
from enum import Enum



def main():
    dummy = TextNode("Text", TextType.link, "https://www.boot.dev")
    print(dummy)


if __name__ == "__main__":
    main()
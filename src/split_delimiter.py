from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        
        if len(node.text.split(delimiter)) > 1:
            split_text = node.text.split(delimiter)
            if len(split_text) % 2 == 0:
                raise ValueError(f"Missing {delimiter} to close code block")
            
            to_add = []
            str_len = len(split_text)
            odds = list(range(1, str_len, 2)) #odds will be the delimited text_type
            evens = list(range(0, str_len, 2)) #evens will be text

            for index in range(0, str_len):
                if index in evens and split_text[index] != '':
                    to_add.append(TextNode(split_text[index], TextType.TEXT))
                if index in odds:
                    to_add.append(TextNode(split_text[index], text_type))
            new_nodes.extend(to_add)
            
        elif len(node.text.split(delimiter)) == 1: 
            new_nodes.append(node)

        
    return new_nodes


                




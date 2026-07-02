from textnode import TextNode, TextType
from capture_regex import extract_markdown_images, extract_markdown_links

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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    #Prepare the list of TextNodes to return
    new_nodes = []
    for node in old_nodes:   #iterate over input nodes
        #Address nodes that are not text by adding them to new_nodes and continuing to the next input node
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        #Address nodes where text field is None or empty string
        if node.text == None or node.text == "":
            raise ValueError("Empty text field")
        
        #Prepare variables to work with. to_add will extend new_nodes. 
        #workingtext will be split with each image and assigned to textfields. 
        #images is the extracted text from working text and goes into the delimiter.
        to_add = textfields =  []
        workingtext = node.text
        images = extract_markdown_images(node.text) 
        if images == []:   #Address when there are no images in the node
            to_add.append(node)
        else:
            for image in images:               
                textfields = workingtext.split(f"![{image[0]}]({image[1]})")  #split workingtext by delimiter and assign to textfields
                if textfields[0] != "":   #Append the half to to_add as a TextNode if not empty
                    to_add.append(TextNode(textfields[0], TextType.TEXT)) 
                to_add.append(TextNode(image[0], TextType.IMAGE, image[1]))  

                workingtext = textfields[1]  #This leaves you with the second half of the split working text to work with. 
                #do this for all images.
            if workingtext != "":   #Remaining working test after the loop should be added to to_add if not empty
                to_add.append(TextNode(workingtext, TextType.TEXT))

        new_nodes.extend(to_add) #Add all the to_add TextNodes to new_nodes at the end of each node loop.
    return new_nodes




def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    #Prepare the list of TextNodes to return
    new_nodes = []
    for node in old_nodes:   #iterate over input nodes
        #Address nodes that are not text by adding them to new_nodes and continuing to the next input node
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        #Address nodes where text field is None or empty string
        if node.text == None or node.text == "":
            raise ValueError("Empty text field")
        
        #Prepare variables to work with. to_add will extend new_nodes. 
        #workingtext will be split with each image and assigned to textfields. 
        #links is the extracted text from working text and goes into the delimiter.
        to_add = textfields =  []
        workingtext = node.text
        links = extract_markdown_links(node.text) 
        if links == []:   #Address when there are no link in the node
            to_add.append(node)
        else:
            for link in links:               
                textfields = workingtext.split(f"[{link[0]}]({link[1]})")  #split workingtext by delimiter and assign to textfields
                if textfields[0] != "":   #Append the half to to_add as a TextNode if not empty
                    to_add.append(TextNode(textfields[0], TextType.TEXT))
                to_add.append(TextNode(link[0], TextType.LINK, link[1])) #append link to to_add
                workingtext = textfields[1]  #This leaves you with the second half of the split working text to work with. 
                #do this for all links.
            if workingtext != "":   #Remaining working test after the loop should be added to to_add if not empty
                to_add.append(TextNode(workingtext, TextType.TEXT))

        new_nodes.extend(to_add) #Add all the to_add TextNodes to new_nodes at the end of each node loop.
    return new_nodes

def text_to_textnode(text: str) -> list[TextNode]:
    NodeList = [TextNode(text, TextType.TEXT)]
    NodeList = split_nodes_delimiter(NodeList, "**", TextType.BOLD)
    NodeList = split_nodes_delimiter(NodeList, "_", TextType.ITALIC)
    NodeList = split_nodes_delimiter(NodeList, "`", TextType.CODE)
    NodeList = split_nodes_image(NodeList)
    NodeList = split_nodes_link(NodeList)
    return NodeList





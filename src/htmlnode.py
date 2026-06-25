

class HTMLNode():
    def __init__(self, tag: str = None, value: str = None, children: list[HTMLNode] = None, props: dict = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method must be implemented by child classes")
    
    def props_to_html(self):
        if self.props is None:
            return ""
        html = ""
        for key, value in self.props.items():
            html += f' {key}="{value}"'
        return html
    
    def __eq__(self, other):
        if not isinstance(other, HTMLNode):
            return NotImplemented
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props
    
    def __repr__(self):
        return f"HTMLNode(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")
        if self.tag is None:
            return str(self.value)
        parentProps = super().props_to_html()
        return f'<{self.tag}{parentProps}>{self.value}</{self.tag}>'
        
    def __repr__(self):
        return f"HTMLNode(tag: {self.tag}, value: {self.value}, props: {self.props})"
    
class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict = None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag")
        if self.children is None:
            raise ValueError("All parent nodes must have a children")
        
        #Prepare the tag
        props = super().props_to_html()
        echo_str = f'<{self.tag}{props}>'

        #To that tag, add the children        
        for child in self.children:
            echo_str = echo_str + child.to_html()
        
        #Now that the children are added, close the parent tag and return
        echo_str = echo_str + f'</{self.tag}>'
        return echo_str




        
    

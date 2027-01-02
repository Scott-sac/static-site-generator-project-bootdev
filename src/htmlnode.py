
class HTMLNode():
    def __init__(self, tag: str | None=None, value: str | None=None, children: list | None=None, props: dict | None=None):
        self.tag = tag # string representing html tag name
        self.value = value # string representing the value of the HTML tag (text inside paragraph)
        self.children = children # list of HTMLNode objects which are children of this node
        self.props = props # dictionary of key/value pairs representing the attributes of the HTML tag

    def to_html(self):
        raise NotImplementedError # this method will be overwritten by child classes

    def props_to_html(self): # turns the props dictionary into an HTML attribute string
        # intentional spaces before attributes as required by HTML
        # formats from dictionary to example: href="https://www.google.com" target="_blank"
        if not self.props:
            return ""
        
        string = ''
        for key, value in self.props.items():
            string += f' {key}="{value}"'  

        return string

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
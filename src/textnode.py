from enum import Enum

class TextType(Enum):
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGES = "image"

class TextNode():
    def __init__(self, TEXT: str, TEXT_TYPE: TextType, URL: str | None = None):
        self.text = TEXT
        self.text_type = TEXT_TYPE
        self.url = URL
    
    def __eq__(self, other):
        if self.text == other.text and self.text_type == other.text_type and self.url == other.url:
            return True
        return False

    def  __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
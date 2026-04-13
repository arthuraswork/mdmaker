from dataclasses import dataclass
from src.baseclass import BaseElement 
@dataclass
class Style(BaseElement):
    classname: str
    style: dict

    def render(self):
        body: str = f".{self.classname}" + " {\n"
        for c, s in self.style.items():
            body += f"{c}: {s};\n"
        
        body += "}"
        return body
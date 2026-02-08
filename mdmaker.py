from dataclasses import dataclass
from src.baseclass import BaseElement

@dataclass
class Document:
    """
    >> document = Document()
    >> document.add(Text.copy('MyText'))
    >> document.export('myfile.md')
    """
    
    def __post_init__(self):
        self.struct: list[BaseElement] = list()

    def add(self, element: BaseElement):
        self.struct.append(element)
    
    def show(self, sep='\n'):
        return f'{sep}'.join([e.render() for e in self.struct])
    
    def export(self, filename: str):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.show())


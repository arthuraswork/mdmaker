from dataclasses import dataclass
from src.baseclass import BaseElement
from style.styles import Style
import markdown

@dataclass
class Document:
    """
    >> document = Document()
    >> document.add(Text.copy('MyText'))
    >> document.export('myfile.md')
    """
    

    def __post_init__(self):
        
        self.struct: list[BaseElement] = list()
        self.styles: list = []

    def add(self, element: BaseElement):
        self.struct.append(element)
    
    def show(self, sep='\n', ishtml=False):
        return f'{sep}'.join([e.render(ishtml) for e in self.struct])
    
    def export(self, filename: str):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.show())

    def export_html(self, filename: str):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.show_html())

    def render_style(self):
        return f'\n'.join([e.render() for e in self.styles]) if self.styles else ''

    def add_style(self, style: Style):
        self.styles.append(style)

    def show_html(self):
        return f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{self.render_style()}
</style>
</head>
<body>
{self.show(ishtml=True)}
</body>
</html>
"""

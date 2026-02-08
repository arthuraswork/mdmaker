from enum import Enum
from dataclasses import dataclass
from copy import deepcopy

class ElementType(Enum):
    Prefix   = "<<"
    Suffix   = ">>"
    Confix   = "<>"
    HTML     = "</>"
    Image    = "![]()"
    Link     = "[]()"
    

@dataclass
class BaseElement:

    def render(self) -> str:
        return '<BaseElement>'
    
@dataclass
class TextElement(BaseElement):
    type:   ElementType 
    value:  str | int | float | None
    spaces: bool = False
    mark:   str  = ""
    
    def render(self) -> str:
        space = ''
        if self.spaces:
            space = ' '

        match self.type:
            case ElementType.Prefix:
                return f"{self.mark}{space}{self.value}"
            case ElementType.Suffix:
                return f"{self.value}{space}{self.mark}"
            case ElementType.Confix:
                return f"{self.mark}{space}{self.value}{space}{self.mark}"
            case ElementType.HTML:
                if self.value:
                    return f"<{self.mark}>{self.value}</{self.mark}>"
                return  f"</{self.mark}>"
        raise ValueError("Unknown ElementType")

    def copy(self, value: str, reference: str = None) -> BaseElement:
        cp = deepcopy(self)
        cp.value = value
        cp.reference = reference
        return cp

    
@dataclass
class ReferenceElement(BaseElement):
    type:   ElementType 
    value:  str | int | float | None    
    reference: str
    def render(self) -> str:

        match self.type:
            case ElementType.Image:
                return f"![{self.value}]({self.reference})"
            case ElementType.Link:
                return f"[{self.value}]({self.reference})"
        raise ValueError("Unknown ElementType")


@dataclass
class TableElement(BaseElement):
    columns: dict[str, list[any]]

    def check(self):
        lengh = 0
        flag = False
        for i in list(self.columns.values()):
            if not flag:
                lengh = len(i)
                flag = True
            if lengh != len(i):
                raise ValueError('columns.len not same')
            
    def render(self):
        self.check()
        header =  '| '+ ' | '.join([name for name, _ in self.columns.items()]) + ' |' 
        line =  '| '+ ' | '.join(['------' for _ in range(len(self.columns))]) + ' |' 
        rows = list(zip(*list(self.columns.values())))
        rows_str = []
        for r in rows:
            rows_str.append('| '+ ' | '.join([f'{v}' for v in r])+ ' |')

        result = header + '\n' + line + '\n' + '\n'.join(rows_str)
        return result 
from enum import Enum
from dataclasses import dataclass
from copy import deepcopy
import markdown
import subprocess

class ElementType(Enum):
    Prefix   = "<<"
    Suffix   = ">>"
    Confix   = "<>"
    HTML     = "</>"
    Image    = "![]()"
    Link     = "[]()"
    

@dataclass
class BaseElement:

    def render(self,ishtml=False) -> str:
        return '<BaseElement>'
    
@dataclass
class TextElement(BaseElement):
    type:   ElementType 
    value:  str | int | float | None
    spaces: bool = False
    mark:   str  = ""
    
    def render(self, ishtml=False) -> str:
        space = ''
        if self.spaces:
            space = ' '
        result = ''
        match self.type:
            case ElementType.Prefix:
                result = f"{self.mark}{space}{self.value}"
            case ElementType.Suffix:
                result = f"{self.value}{space}{self.mark}"
            case ElementType.Confix:
                result = f"{self.mark}{space}{self.value}{space}{self.mark}"
            case ElementType.HTML:
                if self.value:
                    return f"<{self.mark}>{self.value}</{self.mark}>"
                return  f"</{self.mark}>"
        if result:
            if ishtml:
                return markdown.markdown(result, extensions=['tables'])
            return result
        raise ValueError("Unknown ElementType")

    def copy(self, value: str =None, reference: str = None) -> BaseElement:
        cp = deepcopy(self)
        cp.value = value if value else self.value
        cp.reference = reference
        return cp

    
@dataclass
class ReferenceElement(BaseElement):
    type:   ElementType 
    value:  str | int | float | None    
    reference: str
    def render(self, ishtml=False) -> str:

        match self.type:
            case ElementType.Image:
                return f"![{self.value}]({self.reference})"
            case ElementType.Link:
                return f"[{self.value}]({self.reference})"
        raise ValueError("Unknown ElementType")

@dataclass
class ScriptElemnt(BaseElement):
    path: str
    returning: BaseElement
    python_version: str = 'python3'

    def run_script(self):
        result = subprocess.check_output([self.python_version, self.path], text=True)
        return result
    def render(self, ishtml=False):
        result = self.run_script()
        match self.returning.type:
            case ElementType.Image:
                self.returning.reference = result
                return self.returning.render()
            case _:
                if self.returning.type in [ElementType.Suffix, ElementType.Prefix, ElementType.Confix]:
                    self.returning.value = result
                    return self.returning.render()
        raise ValueError(f'<ScriptElement {self.path}> Error on match case, check returning Element')

@dataclass
class HTML(BaseElement):
    value: any
    tag: str
    css_class: str = ''
    attrs: dict[str,str] | None = None

    def add_attrs(self):
        return ''.join([f'{k}="{v}"' for k, v in self.attrs.items()])

    def add_class(self):
        return f'class={self.css_class}' if self.css_class else ''

    def render(self, ishtml=False):
        return f'\t<{self.tag} {self.add_class()} {self.add_attrs() if self.attrs else ''}>{self.value}</{self.tag}>\n'
    
    def copy(self, value):
        cp = deepcopy(self)
        cp.value = value if value else self.value
        return cp



@dataclass
class ConditionElement(BaseElement):
    expression: callable
    on_true: BaseElement
    on_false: BaseElement
    args: tuple[any] = ()

    def render(self, ishtml=False):
        if self.expression(*self.args):
            return self.on_true.render()
        return self.on_false.render()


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
            
    def render(self,ishtml=False):
        self.check()
        header =  '| '+ ' | '.join([str(name) for name, _ in self.columns.items()]) + ' |' 
        line =  '| '+ ' | '.join(['------' for _ in range(len(self.columns))]) + ' |' 
        rows = list(zip(*list(self.columns.values())))
        rows_str = []
        for r in rows:
            rows_str.append('| '+ ' | '.join([f'{v}' for v in r])+ ' |')

        result = header + '\n' + line + '\n' + '\n'.join(rows_str)
        if ishtml:
            return markdown.markdown(result, extensions=['tables'])
        return result 
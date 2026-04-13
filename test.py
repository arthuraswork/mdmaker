from mdmaker import Document
from src.baseclass import TextElement, ElementType, ReferenceElement, TableElement, ScriptElemnt
from templates.templates import Line, Header1
doc = Document()

doc.add(TextElement(ElementType.Prefix, "Заголовок", True, "###"))
doc.add(TextElement(ElementType.Prefix, "Текст", False, ""))
doc.add(TextElement(ElementType.Confix, "Жирный текст", False, "**"))
doc.add(TextElement(ElementType.HTML, "Кнопка", False, "button"))
doc.add(TextElement(ElementType.Confix, "print('Hello World!')", False, "```"))
doc.add(ReferenceElement(ElementType.Link, value="Ссылка", reference="www.google.co"))
doc.add(TableElement({'id': [i for i in range(30)], 'count': [10 for _ in range(30)], 'link': [TextElement(ElementType.Confix, 'Text',False, '**').render() for _ in range(30)]}))
doc.add(Line)
doc.add(Header1.copy('Большой заголовок'))
doc.add(ScriptElemnt('./script.py',Header1.copy('')))

doc.export('file.md')
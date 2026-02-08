from src.baseclass import *

Header3 = TextElement(ElementType.Prefix, "Заголовок", True, "###")
Header2 = TextElement(ElementType.Prefix, "Заголовок", True, "##")
Header1 = TextElement(ElementType.Prefix, "Заголовок", True, "#")
Text = TextElement(ElementType.Prefix, "Текст", False, "")
FatText = TextElement(ElementType.Confix, "Жирный текст", False, "**")
Button = TextElement(ElementType.HTML, "Кнопка", False, "button")
Code = TextElement(ElementType.Confix, "print('Hello World!')", False, "```")
Link = ReferenceElement(ElementType.Link, value="Ссылка", reference="www.google.co")
Line = TextElement(ElementType.Prefix, '---' )
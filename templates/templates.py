from src.baseclass import *

Header6 = TextElement(ElementType.Prefix, "Заголовок", True, "######")
Header5 = TextElement(ElementType.Prefix, "Заголовок", True, "#####")
Header4 = TextElement(ElementType.Prefix, "Заголовок", True, "####")
Header3 = TextElement(ElementType.Prefix, "Заголовок", True, "###")
Header2 = TextElement(ElementType.Prefix, "Заголовок", True, "##")
Header1 = TextElement(ElementType.Prefix, "Заголовок", True, "#")

Text = TextElement(ElementType.Prefix, "Текст", False, "")
ItalicText = TextElement(ElementType.Confix, "Курсив", False, "*")
FatText = TextElement(ElementType.Confix, "Жирный текст", False, "**")
StrikeText = TextElement(ElementType.Confix, "Зачеркнутый", False, "~~")
InlineCode = TextElement(ElementType.Confix, "code", False, "`")

Quote = TextElement(ElementType.Prefix, "Цитата", False, ">")
ListItem = TextElement(ElementType.Prefix, "Элемент списка", False, "-")
EnumItem = TextElement(ElementType.Prefix, "Элемент списка", False, "1.")

Code = TextElement(ElementType.Confix, "print('Hello World!')", False, "```")
CodeInline = TextElement(ElementType.Confix, "x = 1", False, "`")

Link = ReferenceElement(ElementType.Link, value="Ссылка", reference="www.google.com")
Image = ReferenceElement(ElementType.Image, value="Картинка", reference="image.png")

CheckboxOn = TextElement(ElementType.Prefix, "[x]", False, "-")
CheckboxOff = TextElement(ElementType.Prefix, "[ ]", False, "-")

Button = TextElement(ElementType.HTML, "Кнопка", False, "button")
HtmlDiv = TextElement(ElementType.HTML, "div", False, "div")
HtmlSpan = TextElement(ElementType.HTML, "span", False, "span")

Line = TextElement(ElementType.Prefix, "---")

import sys
import pypdfium2 as p
d = p.PdfDocument(sys.argv[1])
page = int(sys.argv[2]) - 1
t = d[page].get_textpage().get_text_range()
print(t)

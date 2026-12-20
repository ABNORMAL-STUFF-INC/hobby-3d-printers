import sys
import pypdfium2 as p
d = p.PdfDocument("/home/hermes/documents/3d-printers-under-5000-pln-2026-12.pdf")
print("pages", len(d))
print((d.get_metadata_dict() or {}).get("Title"))
print(len(d[0].get_textpage().get_text_range()), "chars on cover")

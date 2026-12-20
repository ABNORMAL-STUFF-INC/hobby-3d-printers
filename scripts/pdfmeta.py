import sys
import pypdfium2 as p
path = sys.argv[1] if len(sys.argv) > 1 else "/home/hermes/documents/3d-printers-under-5000-pln-2026-12.pdf"
d = p.PdfDocument(path)
print("pages", len(d))
print((d.get_metadata_dict() or {}).get("Title"))
print(len(d[0].get_textpage().get_text_range()), "chars on cover")

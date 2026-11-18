import sys
try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("NO_PDF_LIB")
        sys.exit(1)

r = PdfReader(r"C:\Users\Nomba User\Downloads\Babatunde Yahaya's Resume.pdf")
print("pages:", len(r.pages))
for i, p in enumerate(r.pages):
    print(f"--- PAGE {i+1} ---")
    print(p.extract_text())

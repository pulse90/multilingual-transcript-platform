from docx import Document
from fpdf import FPDF


def export_txt(text):

    path = "data/reports/transcript.txt"

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return path


def export_docx(text):

    path = "data/reports/transcript.docx"

    doc = Document()
    doc.add_paragraph(text)
    doc.save(path)

    return path


def export_pdf(text):

    path = "data/reports/transcript.pdf"

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.multi_cell(
        0,
        10,
        text
    )

    pdf.output(path)

    return path
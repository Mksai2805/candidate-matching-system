import PyPDF2

def read_pdf(file):
    text = ""
    pdf = PyPDF2.PdfReader(file)
    for page in pdf.pages:
        text += page.extract_text()
    return text

def read_text(file):
    return file.read().decode("utf-8")
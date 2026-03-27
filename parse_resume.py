# file: parse_resume.py
import fitz  #fitz : (PyMuPDF ) used to open and read PDF files.
from docx import Document

def extract_text_from_pdf(pdf_file):
    text = ""  #empty string to hold extracted text
    with fitz.open(stream=pdf_file.read(), filetype="pdf") as pdf:  #open the PDF file
        for page in pdf:  #loop through each page
            text += page.get_text("text")  #extract text and append to 'text' variable
    return text

def extract_text_from_docx(docx_file):
    doc = Document(docx_file)
    return "\n".join([para.text for para in doc.paragraphs])
#for docx files, we use the python-docx library to read and extract text from each paragraph in the document.





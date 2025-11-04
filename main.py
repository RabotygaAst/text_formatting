import pdfminer.high_level
from docx import Document


class convertate:
    file_path: str

    def __init__(self, file_path) -> None:
        self.file_path = file_path

    def pdf_to_txt(self):
        with open(self.file_path, "rb") as file:
            with open("Result.txt", "w", encoding="utf-8") as file1:
                pdfminer.high_level.extract_text_to_fp(file, file1)

    def docx_to_txt(self):
        doc = Document(self.file_path)
        with open("Result.txt", "w", encoding="utf-8") as file:
            for para in doc.paragraphs:
                file.write(para.text + "\n")

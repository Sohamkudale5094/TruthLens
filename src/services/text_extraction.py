from pypdf import PdfReader
import csv
from fastapi import HTTPException

class TextExctaction:

    @staticmethod
    def extract_pdf(path):
        reader=PdfReader(path)
        text=""
        for i in range(len(reader.pages)):
            text+=reader.pages[i].extract_text()
        cleaned_text = text.replace('\n', " ")

        return cleaned_text
    

    @staticmethod
    def extract_txt(path: str) -> str:
        with open(path, "r") as f:
            text = f.read()
        cleaned_text = text.replace("\n", " ")

        print("TEXT",cleaned_text)
        return cleaned_text











    # @staticmethod
    # def extract_csv(path: str) -> str:
    #     text = ""
    #     with open(path, "r") as f:
    #         reader = csv.reader(f)
    #         for row in reader:
    #             line = " ".join(row)
    #             text += line + " "

    #     cleaned_text = text.replace("\n", " ")
    #     return cleaned_text
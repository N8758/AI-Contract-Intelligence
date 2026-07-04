import os
from pathlib import Path
from typing import Dict, List

import fitz


class PDFParser:

    def __init__(self):
        self.supported_extensions = [".pdf"]

    def validate_pdf(self, file_path: str):

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_path} not found.")

        extension = Path(file_path).suffix.lower()

        if extension not in self.supported_extensions:
            raise ValueError("Only PDF files are supported.")

        return True

    def extract_metadata(self, document):

        metadata = document.metadata

        return {
            "title": metadata.get("title"),
            "author": metadata.get("author"),
            "creator": metadata.get("creator"),
            "producer": metadata.get("producer"),
            "subject": metadata.get("subject"),
            "keywords": metadata.get("keywords"),
            "pages": document.page_count,
        }

    def extract_text(self, document):

        pages = []
        full_text = ""

        for page_number in range(document.page_count):

            page = document.load_page(page_number)

            text = page.get_text("text")

            pages.append(
                {
                    "page": page_number + 1,
                    "text": text
                }
            )

            full_text += text + "\n"

        return full_text, pages

    def parse(self, file_path: str) -> Dict:

        self.validate_pdf(file_path)

        document = fitz.open(file_path)

        metadata = self.extract_metadata(document)

        full_text, pages = self.extract_text(document)

        document.close()

        return {

            "success": True,

            "file_name": Path(file_path).name,

            "metadata": metadata,

            "page_count": metadata["pages"],

            "content": full_text,

            "pages": pages
        }


if __name__ == "__main__":

    parser = PDFParser()

    result = parser.parse("data/contracts/sample.pdf")

    print(result["file_name"])

    print(result["page_count"])

    print(result["metadata"])

    print(result["content"][:1000])
from pathlib import Path
from typing import Dict, Optional

from backend.parser.pdf_parser import PDFParser
from backend.parser.email_parser import EmailParser
from backend.parser.json_parser import JSONParser


class DocumentExtractor:

    def __init__(self):
        self.pdf_parser = PDFParser()
        self.email_parser = EmailParser()
        self.json_parser = JSONParser()

    def extract(
        self,
        pdf_file: Optional[str] = None,
        email_file: Optional[str] = None,
        json_file: Optional[str] = None,
    ) -> Dict:

        result = {
            "success": True,
            "contract": {},
            "email": {},
            "metadata": {},
            "errors": [],
        }

        if pdf_file:

            try:

                pdf = self.pdf_parser.parse(pdf_file)

                result["contract"] = {
                    "file_name": pdf["file_name"],
                    "page_count": pdf["page_count"],
                    "metadata": pdf["metadata"],
                    "content": pdf["content"],
                }

            except Exception as e:

                result["errors"].append(str(e))

        if email_file:

            try:

                email = self.email_parser.parse(email_file)

                result["email"] = email

            except Exception as e:

                result["errors"].append(str(e))

        if json_file:

            try:

                json_data = self.json_parser.parse(json_file)

                result["metadata"] = json_data["data"]

            except Exception as e:

                result["errors"].append(str(e))

        result["success"] = len(result["errors"]) == 0

        return result

    def extract_folder(self, folder_path: str):

        pdf_file = None
        email_file = None
        json_file = None

        folder = Path(folder_path)

        for file in folder.iterdir():

            extension = file.suffix.lower()

            if extension == ".pdf":
                pdf_file = str(file)

            elif extension == ".eml":
                email_file = str(file)

            elif extension == ".json":
                json_file = str(file)

        return self.extract(
            pdf_file=pdf_file,
            email_file=email_file,
            json_file=json_file,
        )


if __name__ == "__main__":

    extractor = DocumentExtractor()

    result = extractor.extract(
        pdf_file="data/contracts/sample.pdf",
        email_file="data/emails/sample.eml",
        json_file="data/json/sample.json",
    )

    print(result)
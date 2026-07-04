import os
from pathlib import Path
from typing import Dict
from email import policy
from email.parser import BytesParser


class EmailParser:

    def __init__(self):
        self.supported_extensions = [".eml"]

    def validate_email(self, file_path: str):

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_path} not found.")

        extension = Path(file_path).suffix.lower()

        if extension not in self.supported_extensions:
            raise ValueError("Only .eml files are supported.")

        return True

    def parse(self, file_path: str) -> Dict:

        self.validate_email(file_path)

        with open(file_path, "rb") as file:
            message = BytesParser(policy=policy.default).parse(file)

        body = ""

        if message.is_multipart():

            for part in message.walk():

                content_type = part.get_content_type()

                if content_type == "text/plain":

                    try:
                        body += part.get_content()
                    except Exception:
                        pass

        else:

            body = message.get_content()

        attachments = []

        for part in message.iter_attachments():

            attachments.append(
                {
                    "filename": part.get_filename(),
                    "content_type": part.get_content_type()
                }
            )

        return {

            "success": True,

            "subject": message.get("Subject"),

            "from": message.get("From"),

            "to": message.get("To"),

            "cc": message.get("Cc"),

            "date": message.get("Date"),

            "body": body,

            "attachments": attachments

        }


if __name__ == "__main__":

    parser = EmailParser()

    result = parser.parse("data/emails/sample.eml")

    print(result["subject"])
    print(result["from"])
    print(result["to"])
    print(result["body"][:1000])
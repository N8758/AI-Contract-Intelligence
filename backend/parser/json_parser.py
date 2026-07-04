import json
import os
from pathlib import Path
from typing import Dict, Any


class JSONParser:

    def __init__(self):
        self.supported_extensions = [".json"]

    def validate_json(self, file_path: str):

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_path} not found.")

        extension = Path(file_path).suffix.lower()

        if extension not in self.supported_extensions:
            raise ValueError("Only JSON files are supported.")

        return True

    def load_json(self, file_path: str) -> Dict[str, Any]:

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def extract_summary(self, data: Dict[str, Any]):

        return {

            "total_keys": len(data),

            "keys": list(data.keys()),

            "has_contract": "contract" in data,

            "has_customer": "customer" in data,

            "has_vendor": "vendor" in data,

            "has_email": "email" in data

        }

    def parse(self, file_path: str):

        self.validate_json(file_path)

        data = self.load_json(file_path)

        summary = self.extract_summary(data)

        return {

            "success": True,

            "file_name": Path(file_path).name,

            "summary": summary,

            "data": data

        }


if __name__ == "__main__":

    parser = JSONParser()

    result = parser.parse("data/json/sample.json")

    print(result["file_name"])

    print(result["summary"])

    print(result["data"])
import os
import shutil
from pathlib import Path
from typing import List


class StorageService:

    def __init__(

        self,

        upload_dir: str = "storage",

    ):

        self.upload_dir = Path(upload_dir)

        self.upload_dir.mkdir(

            parents=True,

            exist_ok=True,

        )

    def save_file(

        self,

        source_path: str,

        filename: str = None,

    ) -> str:

        source = Path(source_path)

        if not source.exists():

            raise FileNotFoundError(

                f"{source_path} not found."

            )

        if filename is None:

            filename = source.name

        destination = self.upload_dir / filename

        shutil.copy2(

            source,

            destination,

        )

        return str(destination)

    def file_exists(

        self,

        filename: str,

    ) -> bool:

        return (

            self.upload_dir / filename

        ).exists()
    def delete_file(

        self,

        filename: str,

    ) -> bool:

        file_path = self.upload_dir / filename

        if not file_path.exists():

            return False

        file_path.unlink()

        return True


    def get_file(

        self,

        filename: str,

    ) -> str:

        file_path = self.upload_dir / filename

        if not file_path.exists():

            raise FileNotFoundError(

                f"{filename} not found."

            )

        return str(file_path)


    def list_files(

        self,

    ) -> List[str]:

        return [

            file.name

            for file in self.upload_dir.iterdir()

            if file.is_file()

        ]


    def get_file_size(

        self,

        filename: str,

    ) -> int:

        file_path = self.upload_dir / filename

        if not file_path.exists():

            raise FileNotFoundError(

                f"{filename} not found."

            )

        return file_path.stat().st_size


    def create_directory(

        self,

        directory_name: str,

    ) -> str:

        directory = self.upload_dir / directory_name

        directory.mkdir(

            parents=True,

            exist_ok=True,

        )

        return str(directory)
    def clear_storage(

        self,

    ) -> int:

        deleted = 0

        for item in self.upload_dir.iterdir():

            if item.is_file():

                item.unlink()

                deleted += 1

        return deleted


    def close(

        self,

    ):

        pass


if __name__ == "__main__":

    service = StorageService()

    print("=" * 60)

    print("STORAGE SERVICE TEST")

    print("=" * 60)

    print()

    print("Storage Directory")

    print(

        service.upload_dir

    )

    print()

    print("Available Files")

    print(

        service.list_files()

    )

    print()

    try:

        files = service.list_files()

        if files:

            first_file = files[0]

            print(

                "First File:",

                first_file,

            )

            print(

                "Exists:",

                service.file_exists(first_file),

            )

            print(

                "Size:",

                service.get_file_size(first_file),

                "bytes",

            )

        else:

            print("No files found in storage.")

    except Exception as e:

        print(str(e))

    print()

    print("=" * 60)

    print("Storage Service Completed")

    print("=" * 60)

    service.close()
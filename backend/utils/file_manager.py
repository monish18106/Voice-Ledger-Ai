from pathlib import Path
import uuid


class FileManager:

    TEMP_DIR = Path("temp")

    @classmethod
    def create_temp_file(cls, extension: str) -> Path:

        cls.TEMP_DIR.mkdir(exist_ok=True)

        filename = f"{uuid.uuid4()}.{extension}"

        return cls.TEMP_DIR / filename

    @classmethod
    def delete_file(cls, path: Path):

        if path.exists():
            path.unlink()
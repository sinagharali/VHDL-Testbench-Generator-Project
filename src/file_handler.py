from pathlib import Path


class FileHandler:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def read(self):
        """Read the file content and return it as a string."""
        if not self.file_path.exists():
            msg = f"File not found: {self.file_path}"
            raise FileNotFoundError(msg)
        with self.file_path.open("r") as file_:
            content = file_.read()
        return content

    def write(self, content: str, output_path: str | None = None):
        """Write the given content to a file."""
        target_path = Path(output_path) if output_path else self.file_path
        with target_path.open("w") as file_:
            file_.write(content)
        return target_path

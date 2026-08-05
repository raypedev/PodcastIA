from pathlib import Path

from tools.base_tool import BaseTool


class FileTool(BaseTool):

    def save_text(self, path: str, content: str):

        file = Path(path)

        file.parent.mkdir(parents=True, exist_ok=True)

        file.write_text(
            content,
            encoding="utf-8"
        )

    def load_text(self, path: str):

        file = Path(path)

        return file.read_text(
            encoding="utf-8"
        )

    def exists(self, path: str):

        return Path(path).exists()
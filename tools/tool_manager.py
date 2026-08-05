from tools.file_tool import FileTool


class ToolManager:

    def __init__(self):

        self.tools = {
            "file": FileTool()
        }

    def get(self, name: str):

        return self.tools[name]
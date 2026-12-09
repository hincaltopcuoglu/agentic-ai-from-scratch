from tools.calculator import CalculatorTool
from tools.current_time import CurrentTimeTool


class ToolRegistry:
    def __init__(self):

        self.tools = {}

        self.register(CalculatorTool())
        self.register(CurrentTimeTool())

    def register(self, tool):

        if not tool.name:
            raise ValueError("Tool name cannot be empty")

        if tool.name in self.tools:
            raise ValueError(f"Tool already registered: {tool.name}")

        self.tools[tool.name] = tool

    def get_tool(self, name):
        return self.tools.get(name)

    def list_tools(self):

        return {name: tool.description for name, tool in self.tools.items()}

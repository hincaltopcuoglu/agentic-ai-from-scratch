import json
from registry import ToolRegistry


class ToolDispatcher:
    def __init__(self, registry):
        self.registry = registry

    def dispatch(self, tool_call):

        tool_name = tool_call.function.name

        tool = self.registry.get_tool(tool_name)

        if tool is None:
            raise ValueError(f"Unknown tool: {tool_name}")

        arguments = json.loads(tool_call.function.arguments)

        return tool.execute(**arguments)

import json
from registry import ToolRegistry
from tools.exceptions import ToolNotFoundError, ToolExecutionError


class ToolDispatcher:
    def __init__(self, registry):
        self.registry = registry

    def dispatch(self, tool_call):

        tool_name = tool_call.function.name

        tool = self.registry.get_tool(tool_name)

        if tool is None:
            raise ToolNotFoundError(f"Unknown tool: {tool_name}")

        arguments = json.loads(tool_call.function.arguments)

        try:
            return tool.execute(**arguments)
        except (ValueError, TypeError, ZeroDivisionError, SyntaxError) as e:
            raise ToolExecutionError(str(e)) from e

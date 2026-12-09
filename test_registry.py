from registry import ToolRegistry

registry = ToolRegistry()

print("Available tools:")
print(registry.list_tools())

print("\nCalculator:")
calculator = registry.get_tool("calculate")
print(calculator.execute("1250 + 3750"))

print("\nCurrent time:")
time_tool = registry.get_tool("get_current_time")
print(time_tool.execute())

print("\nUnknown tool:")
print(registry.get_tool("delete_database"))

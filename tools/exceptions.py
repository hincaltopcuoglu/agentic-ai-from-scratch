class ToolError(Exception):
    """Base excetion for expected tool errors."""


class ToolNotFoundError(ToolError):
    """Raised when a requested tool does not exist."""


class ToolExecutionError(ToolError):
    """Raised when a tool a tool execution fails."""

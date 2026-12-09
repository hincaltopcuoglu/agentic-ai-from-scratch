from datetime import datetime
from zoneinfo import ZoneInfo

from tools.base import BaseTool


class CurrentTimeTool(BaseTool):
    name = "get_current_time"
    description = "Get the current time in Istanbul"

    def execute(self):

        current_time = datetime.now(ZoneInfo("Europe/Istanbul"))

        return current_time.strftime("%Y-%m-%d %H:%M:%S")

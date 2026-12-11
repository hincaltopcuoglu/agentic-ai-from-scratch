from registry import ToolRegistry
from dispatcher import ToolDispatcher
from agent import Agent


registry = ToolRegistry()
dispatcher = ToolDispatcher(registry)

agent = Agent(dispatcher=dispatcher, max_iterations=5)


response = agent.run(
    "10 / 0 işlemini hesap makinesiyle hesapla. Hata alırsan aynı işlemi tekrar dene."
)


print(response)

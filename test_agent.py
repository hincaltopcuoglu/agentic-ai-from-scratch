from registry import ToolRegistry
from dispatcher import ToolDispatcher
from agent import Agent


registry = ToolRegistry()
dispatcher = ToolDispatcher(registry)

agent = Agent(dispatcher=dispatcher, max_iterations=5)


response = agent.run(
    "Bana 10 farklı matematiksel işlem yap. Her işlem için hesap makinesini kullan."
)


print(response)

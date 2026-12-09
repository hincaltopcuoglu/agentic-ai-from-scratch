from llm_client import client
from tool_schemas import tools
from registry import ToolRegistry
from dispatcher import ToolDispatcher


registry = ToolRegistry()
dispatcher = ToolDispatcher(registry)

messages = [
    {"role": "user", "content": "1250 + 3750 kaçtır? Hesap makinesi aracını kullan."}
]

response = client.chat.completions.create(
    model="MiniMax-M3.1-Flash",
    messages=messages,
    tools=tools,
    tool_choice="auto",
    reasoning_effort="low",
    max_completion_tokens=4096,
)

message = response.choices[0].message

if message.tool_calls:
    messages.append(message.model_dump(exclude_none=True))

    for tool_call in message.tool_calls:
        result = dispatcher.dispatch(tool_call)

        messages.append(
            {"role": "tool", "tool_call_id": tool_call.id, "content": str(result)}
        )

        final_response = client.chat.completions.create(
            model="MiniMax-M3.1-Flash",
            messages=messages,
            tools=tools,
            tool_choice="auto",
            reasoning_effort="low",
            max_completion_tokens=4096,
        )

        print(final_response.choices[0].message.content)
else:
    print("LLM response:", message.content)

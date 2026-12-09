from llm_client import client
from tool_schemas import tools


class Agent:
    def __init__(self, dispatcher, max_iterations=5, max_tool_calls=10):

        self.dispatcher = dispatcher
        self.max_iterations = max_iterations
        self.max_tool_calls = max_tool_calls

    def run(self, user_input):

        tool_call_count = 0
        messages = [{"role": "user", "content": user_input}]

        for iteration in range(self.max_iterations):
            print(f"\nIteration: {iteration + 1}")
            response = client.chat.completions.create(
                model="MiniMax-M3.1-Flash",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                reasoning_effort="low",
                max_completion_tokens=4096,
            )

            message = response.choices[0].message

            if not message.tool_calls:
                return message.content

            messages.append(message.model_dump(exclude_none=True))

            for index, tool_call in enumerate(message.tool_calls):
                if tool_call_count >= self.max_tool_calls:
                    for remaining_call in message.tool_calls[index:]:
                        messages.append(
                            {
                                "role": "tool",
                                "tool_call_id": remaining_call.id,
                                "content": "Tool call skipped: maximum tool call limit reached.",
                            }
                        )

                    response = client.chat.completions.create(
                        model="MiniMax-M3.1-Flash",
                        messages=messages,
                        tools=tools,
                        tool_choice="none",
                        reasoning_effort="low",
                        max_completion_tokens=4096,
                    )

                    return response.choices[0].message.content

                tool_call_count += 1

                print(f"Executing tool: {tool_call.function.name}")
                result = self.dispatcher.dispatch(tool_call)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result),
                    }
                )

        return "Maximum iteration limit reached"

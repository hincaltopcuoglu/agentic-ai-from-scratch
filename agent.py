from llm_client import client
from tool_schemas import tools
from tools.exceptions import ToolError


class Agent:
    def __init__(self, dispatcher, max_iterations=5, max_tool_calls=10):

        self.dispatcher = dispatcher
        self.max_iterations = max_iterations
        self.max_tool_calls = max_tool_calls
        self.failed_calls = set()

    def run(self, user_input):
        self.failed_calls.clear()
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
                name = tool_call.function.name
                arguments = tool_call.function.arguments
                call_key = (name, arguments)

                if call_key in self.failed_calls:
                    print("Repeated failed tool call blocked.")
                    return "Agent stopped: This tool call has already failed."
                    # result = "Tool call blocked: This exact call has already failed."
                    # print("BLOCKED:", result)
                    # messages.append(
                    # {
                    #    "role": "tool",
                    #    "tool_call_id": tool_call.id,
                    #    "consent": result,
                    # }
                    # )
                # continue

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
                try:
                    # raise RuntimeError("Unexpected test error")
                    result = self.dispatcher.dispatch(tool_call)
                except ToolError as e:
                    self.failed_calls.add(call_key)
                    result = f"Tool error: {e}"

                except Exception as e:
                    # result = "Unexpected internal error occured."
                    print(f"Unexpected error: {type(e).__name__}: {e}")
                    return "An internal error occurred while executing a tool."

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result),
                    }
                )

        return "Maximum iteration limit reached"

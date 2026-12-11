from llm_client import client

response = client.chat.completions.create(
    model="MiniMax-M3.1-Flash",
    messages=[{"role": "user", "content": "Merhaba. Tek cümleyle kendini tanıt."}],
)

print(response.choices[0].message.content)

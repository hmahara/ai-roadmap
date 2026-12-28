from config import MODEL, client, text_of

response = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    messages=[{"role": "user", "content": "Say hello world, then explain in two sentences what an AI agent is."}],
)

print(text_of(response))
print("stop_reason:", response.stop_reason)
print("tokens in/out:", response.usage.input_tokens, response.usage.output_tokens)

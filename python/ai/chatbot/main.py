from openai import OpenAI
client = OpenAI()

msg = input("Ask me: ")
response = client.responses.create(
    model="gpt-4.1-mini",
    input=msg
)
print(response.output_text)

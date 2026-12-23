from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="something-doesnt-matter",
)

response = client.chat.completions.create(
    model="gemma4:12b-it-qat",
    messages=[
    {
        "role": "system",
        "content": "You are a Senior Full Stack Developer."
    },
    {
        "role": "user",
        "content": "What to do with your life?"
    }
    ],
    temperature=0.7,
)

print(response.choices[0].message.content)

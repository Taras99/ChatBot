import os
from openai import OpenAI

# Load key from environment
# Before running: export OPENAI_API_KEY="your_key_here"
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # You can change this to another available model
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Exiting chat.")
            break
        response = chat_with_gpt(user_input)
        print(f"ChatBot: {response}")

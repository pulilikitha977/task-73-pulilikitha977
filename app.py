import os
import json
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

file_name = "conversation.json"

# Load old conversation
try:
    with open(file_name, "r") as file:
        conversation = json.load(file)
except FileNotFoundError:
    conversation = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Save user message
    conversation.append({
        "role": "user",
        "content": user_input
    })

    # Send complete history
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation
    )

    ai_reply = response.choices[0].message.content

    print("Bot:", ai_reply)

    # Save bot response
    conversation.append({
        "role": "assistant",
        "content": ai_reply
    })

    # Write to JSON file
    with open(file_name, "w") as file:
        json.dump(conversation, file, indent=4)
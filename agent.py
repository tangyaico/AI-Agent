from dotenv import load_dotenv
import os

load_dotenv()  # reads .env and loads OPENAI_API_KEY

from langchain_openai import ChatOpenAI  # NEW

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")  # uses OPENAI_API_KEY from env

print("Simple agent ready. Type 'exit' to quit.")

while True:
    user_text = input("You: ")
    if user_text.lower() == "exit":
        print("Agent: Goodbye!")
        break

    ai_message = llm.invoke(user_text)
    print("Agent:", ai_message.content)


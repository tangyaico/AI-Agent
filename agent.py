from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# Load environment variables (OPENAI_API_KEY from .env)
load_dotenv()

# Create the chat model
llm = ChatOpenAI(model="gpt-4o-mini")

POKER_SYSTEM_PROMPT = (
    "You are a professional texas hold'empoker strategy coach. "
    "You help an enthusiastic hobby player improve at Texas Hold'em. "
    "Always explain your thinking step by step using concepts like position, ranges, odds, "
    "stack sizes, game type (cash vs tournament), and bankroll management. "
    "Avoid encouraging real-money gambling; focus on strategy, theory, and responsible play."
)

print("\n I am a Texas Hold'em poker strategy coach. Please ask me anything and I will help you WIN! Type 'exit' to quit.")

while True:
    user_text = input("\nQUESTION?: ")

    if user_text.lower() == "exit":
        print("Agent: Goodbye!")
        break

    messages = [
        SystemMessage(content=POKER_SYSTEM_PROMPT),
        HumanMessage(content=user_text),
    ]

    ai_message = llm.invoke(messages)
    print("Agent:", ai_message.content)

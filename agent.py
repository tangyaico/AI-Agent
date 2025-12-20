from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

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

print("Poker agent with memory. Type 'exit' to quit.")  # <-- optional new line

history = []  # <-- NEW: global history list for this session

while True:
    user_text = input("\nQUESTION?: ")

    if user_text.lower() == "exit":
        print("Agent: Goodbye!")
        break
 
    # NEW: build messages from system + history + new user
    messages = [SystemMessage(content=POKER_SYSTEM_PROMPT)] + history + [
        HumanMessage(content=user_text)
    ]

    ai_message = llm.invoke(messages)
    print("Agent:", ai_message.content)

    # NEW: append this turn to history
    history.append(HumanMessage(content=user_text))
    history.append(AIMessage(content=ai_message.content))
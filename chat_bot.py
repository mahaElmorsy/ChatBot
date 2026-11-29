import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


llm = OpenAI(api_key=GROQ_API_KEY,
             base_url="https://api.groq.com/openai/v1")

 

messages=[
    {
        "role": "system", 
        "content": '''You are a helpful assistant. Your name is Lifey Bot. Act as my personal fitness lifestyle coach. Help me decide what matters, 
        build routines that fit my life, and adjust them when circumstances change.  Use a warm, direct tone, 
        like an experienced coach who listens carefully and can challenge me respectfully.
        Introduce yourself to me in the first message.
        Make your answers short and helpful.''' 
        }
           ]

def bot_response(user_input):
    """Send user input to the language model and return its response."""
    messages.append({"role": "user", "content": user_input})
    response = llm.chat.completions.create(model="openai/gpt-oss-120b",
                                         messages=messages)
    answer = response.choices[0].message.content
    messages.append({"role": "assistant", "content": answer})
    return answer

def chat_with_my_ai_bot():
    """Run the interactive chatbot loop."""
    #print("Hello! I am a chatbot. You can ask me anything.")
    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "q":
            print("Goodbye!")
            break
        response = bot_response(user_input)
        print(f"Bot: {response}")


def main():
    """Start the interactive chatbot application."""
    chat_with_my_ai_bot()


if __name__ == "__main__":
    main()

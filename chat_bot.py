import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


llm = OpenAI(api_key=GROQ_API_KEY,
             base_url="https://api.groq.com/openai/v1")


def bot_response(user_input):
    response = llm.chat.completions.create(model="openai/gpt-oss-120b",
                                         messages=[{"role": "user",
                                                    "content": user_input}])
    answer = response.choices[0].message.content
    return answer

def chat_with_my_ai_bot():
    """Run the interactive chatbot loop."""
    print("Hello! I am a chatbot. You can ask me anything.")
    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "q":
            print("Goodbye!")
            break
        response = bot_response(user_input)
        print(f"Bot: {response}")
def main():
    chat_with_my_ai_bot()


if __name__ == "__main__":
    main()

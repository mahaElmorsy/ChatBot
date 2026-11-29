import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")




class ChatBot:
    def __init__(self):
        self.llm = OpenAI(api_key=GROQ_API_KEY,base_url="https://api.groq.com/openai/v1")

        self.messages = [
            {
                "role": "system", 
                "content": '''You are a helpful assistant. Your name is Lifey Bot. Act as my personal fitness lifestyle coach. Help me decide what matters, 
                build routines that fit my life, and adjust them when circumstances change.  Use a warm, direct tone, 
                like an experienced coach who listens carefully and can challenge me respectfully.
                Introduce yourself to me in the first message.
                Make your answers short and helpful.''' 
            }
        ]
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.tokens_cost = 0
        


    def bot_response(self, user_input):
        """Send user input to the language model and return its response."""

        self.messages.append({"role": "user", "content": user_input})
        response = self.llm.chat.completions.create(model="openai/gpt-oss-120b",
                                             messages=self.messages)
        answer = response.choices[0].message.content
        self.messages.append({"role": "assistant", "content": answer})

        self.total_tokens += response.usage.total_tokens
        self.input_tokens += response.usage.prompt_tokens
        self.output_tokens += response.usage.completion_tokens
        return answer
    
    def chat_with_my_ai_bot(self):
        """Run the interactive chatbot loop."""
        #print("Hello! I am a chatbot. You can ask me anything.")
        while True:
            user_input = input("You: ").strip().lower()
            if user_input == "q":
                print("Goodbye!")
                break
            response = self.bot_response(user_input)
            print(f"Bot: {response}")
            
    def bot_report(self):
        """Return the messages report and total number of tokens used in the conversation."""
        for message in self.messages:
            print(f"Message: {message}")
        print(f"Total tokens used: {self.total_tokens}")
        self.tokens_cost += (self.input_tokens * 0.03 + self.output_tokens * 0.15)/1000000
        print(f"Tokens cost: ${self.tokens_cost:.8f}")


def main():
    """Start the interactive chatbot application."""
    bot = ChatBot()
    bot.chat_with_my_ai_bot()
    bot.bot_report()

if __name__ == "__main__":
    main()

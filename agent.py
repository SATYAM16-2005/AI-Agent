import os
import google.generativeai as genai
from dotenv import load_dotenv
from tools import tools

# Load environment variables
load_dotenv()

# Configure the Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    # If no API key is provided, we can still show the logic but execution will fail at runtime
    print("WARNING: GEMINI_API_KEY not found in .env file.")

genai.configure(api_key=api_key)

class AIAgent:
    def __init__(self, model_name="gemini-1.5-flash"):
        # Initialize model with tool calling enabled
        self.model = genai.GenerativeModel(
            model_name=model_name,
            tools=tools
        )
        self.chat = self.model.start_chat(enable_automatic_function_calling=True)

    def ask(self, prompt: str):
        """Send a prompt to the agent and get a response."""
        print(f"\n[User]: {prompt}")
        
        try:
            response = self.chat.send_message(prompt)
            # The enable_automatic_function_calling=True handle the tool execution 
            # and final response generation automatically in one go.
            print(f"[Agent]: {response.text}")
            return response.text
        except Exception as e:
            error_msg = f"An error occurred: {e}"
            print(f"[Agent Error]: {error_msg}")
            return error_msg

if __name__ == "__main__":
    agent = AIAgent()
    
    print("--- AI Agent Prototype Started ---")
    print("Type 'exit' to quit.")
    
    while True:
        user_input = input("\nQuery: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        agent.ask(user_input)

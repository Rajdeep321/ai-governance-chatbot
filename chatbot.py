import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
conversation_history = []

SYSTEM_PROMPT = """You are an expert assistant specializing in AI Governance 
and AI Product Management. You help users understand:
- Responsible AI development principles
- Policy frameworks like EU AI Act and NIST AI RMF
- AI evaluation methodologies and rubric design
- Product strategy in the AI space
- AI risk assessment and mitigation

Always be clear, structured, and practical in your responses."""

def chat(user_message):
    """Send a message and get a response."""
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=conversation_history
    )
    
    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

def main():
    """Main function to run the chatbot."""
    print("=" * 50)
    print("AI Governance & Product Management Chatbot")
    print("=" * 50)
    print("Type 'quit' to exit")
    print("Type 'clear' to reset conversation history")
    print("=" * 50 + "\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Goodbye!")
            break
            
        if user_input.lower() == 'clear':
            conversation_history.clear()
            print("Conversation history cleared.\n")
            continue
        
        print("\nAssistant: ", end="")
        response = chat(user_input)
        print(f"{response}\n")

if __name__ == "__main__":
    main()
# Simple AI Agent (Stable Version)

def calculate(expression):
    try:
        return str(eval(expression))
    except:
        return "Invalid calculation"

def ai_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if "hello" in user_input:
        return "Hello! How can I help you?"

    # AI explanation
    elif "what is ai" in user_input:
        return "AI stands for Artificial Intelligence. It means machines that can think and learn like humans."

    # Business ideas
    elif "business" in user_input:
        return "1. Home tiffin service\n2. Instagram food page\n3. Local delivery service"

    # Motivation
    elif "motivate" in user_input:
        return "Start small, stay consistent, and you will succeed."

    # Default response
    else:
        return "I am a basic AI agent. I can help with simple tasks like calculations, ideas, and basic questions."

print("🤖 Stable AI Agent (type 'help' or 'exit')\n")

while True:
    user = input("You: ").strip()

    if user.lower() == "exit":
        print("Exiting...")
        break

    elif user.lower() == "help":
        print("""
Commands:
- calc 5+10
- ask about AI
- business ideas
- motivate me
- exit
""")

    elif user.lower().startswith("calc"):
        expr = user[4:].strip()
        print("AI:", calculate(expr))

    else:
        print("AI:", ai_response(user))

import re

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Check for greetings
    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return "Hello! How can I help you today?"

    # Check for good morning
    elif "good morning" in user_input:
        return "Good morning! Have a wonderful day!"

    # Check for good afternoon
    elif "good afternoon" in user_input:
        return "Good afternoon! How can I assist you?"

    # Check for good evening
    elif "good evening" in user_input:
        return "Good evening! How are you?"

    # Check for chatbot identity
    elif "your name" in user_input or "who are you" in user_input:
        return "I am CodeBot, a simple rule-based chatbot."

    # Check for well-being
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    # Check for capabilities
    elif "what can you do" in user_input:
        return "I can answer greetings and some common questions."

    # Check for time-related questions
    elif "what is your purpose" in user_input:
        return "My purpose is to interact with users using predefined rules."

    # Check for thanks
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome! Happy to help."

    # Check for goodbye
    elif re.search(r"\b(bye|goodbye|exit)\b", user_input):
        return "Goodbye! Have a nice day."

    # Fallback response for unknown input
    else:
        return "Sorry, I don't understand that. Can you ask something else?"


# Main chatbot program
print("===================================")
print("       Welcome to CodeBot!")
print("===================================")
print("Type 'bye' to end the conversation.\n")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("CodeBot:", response)

    # Stop the chatbot when the user says goodbye
    if re.search(r"\b(bye|goodbye|exit)\b", user_input.lower()):
        break

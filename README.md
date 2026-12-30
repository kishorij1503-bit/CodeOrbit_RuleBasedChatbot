# Rule-Based Chatbot – CodeBot

## Project Description

CodeBot is a simple rule-based chatbot developed using Python as part of the CodeOrbit Tech Artificial Intelligence Internship.

It interacts with users through text input and provides predefined responses based on keywords and patterns using conditional statements and regular expressions.

## Features

- Responds to common greetings like Hi, Hello and Hey.
- Handles good morning, good afternoon and good evening messages.
- Introduces itself as CodeBot.
- Responds to questions about its capabilities and purpose.
- Answers simple well-being questions.
- Responds to thank-you messages.
- Provides a fallback response for unknown inputs.
- Ends the conversation when the user types Bye, Goodbye or Exit.

## Technologies Used

- Python
- Regular Expressions (`re` module)

## Project Structure

```text
CodeOrbit_RuleBasedChatbot/
│
├── chatbot.py
└── README.md
```

## How to Run the Project

1. Install Python on your computer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python chatbot.py
```

5. Type a message and interact with the chatbot.
6. Type `bye`, `goodbye` or `exit` to end the conversation.

## Sample Output

```text
===================================
       Welcome to CodeBot!
===================================
Type 'bye' to end the conversation.

You: Hello
CodeBot: Hello! How can I help you today?

You: How are you?
CodeBot: I'm doing great! Thanks for asking.

You: What is your name?
CodeBot: I am CodeBot, a simple rule-based chatbot.

You: Thank you
CodeBot: You're welcome! Happy to help.

You: bye
CodeBot: Goodbye! Have a nice day.
```

## Learning Outcomes

- Learned to create a simple chatbot using Python.
- Understood the use of if-elif-else conditions.
- Learned basic regular expressions.
- Practised handling user input and generating responses.

## Internship

**Organization:** CodeOrbit Tech

**Internship Domain:** Artificial Intelligence

**Project:** Rule-Based Chatbot

**Language:** Python
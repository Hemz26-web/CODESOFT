import re
import random

# Predefined patterns and responses
PATTERNS = [
    (r'\bhi\b|\bhello\b|\bhey\b', ["Hello! 👋 How can I help you today?", "Hi there! What can I do for you?"]),
    (r'\bwhat is your name\b|\bwho are you\b', ["I'm CODSOFT intern helper bot.", "Call me CODBot. I'm here to help with your tasks."]),
    (r'\bhelp\b|\bwhat can you do\b', ["I can show you examples of projects: chatbot, tic-tac-toe AI, recommendation system. Which one do you want?"]),
    (r'\bbye\b|\bexit\b|\bquit\b', ["Goodbye! Best of luck with your internship 👋", "See you — good luck!"]),
    (r'\bthank(s| you)?\b', ["You're welcome!", "No problem — happy to help!"]),
    (r'\btell me a joke\b|\bjoke\b', [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
        "Why did the developer go broke? Because he used up all his cache."
    ]),
    (r'\bweather\b', ["I can't check live weather here, but you can use an API like OpenWeatherMap for that."]),
    (r'\bprojects?\b|\btasks?\b', ["You can complete: chatbot (this), tic-tac-toe AI, recommendation system. Which one do you want code for?"]),
    (r'.*', [None])  # fallback
]

FALLBACKS = [
    "Sorry, I didn't get that. Could you rephrase?",
    "I don't understand. Try: 'help', 'projects', or 'tell me a joke'.",
]

def respond(message: str) -> str:
    message = message.lower()
    for pattern, responses in PATTERNS:
        if re.search(pattern, message):
            if responses[0] is None:
                break
            return random.choice(responses)
    return random.choice(FALLBACKS)

def main():
    print("Simple Rule-Based Chatbot (type 'exit' or 'bye' to quit)\n")
    while True:
        user = input("You: ").strip()
        if not user:
            continue
        reply = respond(user)
        print("Bot:", reply)
        if re.search(r'\bbye\b|\bexit\b|\bquit\b', user.lower()):
            break

if __name__ == "__main__":
    main()

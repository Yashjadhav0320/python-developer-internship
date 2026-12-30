
import random
import re


class AIChatbot:

    def __init__(self):
        self.name = "Python Assistant"

        self.responses = {
            "greeting": [
                "Hello! How can I help you?",
                "Hi there! Nice to meet you.",
                "Hey! What would you like to know?"
            ],

            "goodbye": [
                "Goodbye! Have a great day!",
                "See you again!",
                "Take care!"
            ],

            "thanks": [
                "You're welcome!",
                "Happy to help!",
                "Anytime!"
            ],

            "name": [
                "I am Python Assistant, your chatbot.",
                "My name is Python Assistant."
            ],

            "python": [
                "Python is a popular programming language.",
                "Python is used in AI, automation, web development and data science."
            ],

            "help": [
                "You can ask me about Python, my name, or general greetings.",
                "Try asking: What is Python? or Who are you?"
            ],

            "default": [
                "Sorry, I didn't understand that.",
                "Could you please rephrase your question?",
                "Interesting! Can you tell me more?"
            ]
        }

    def preprocess(self, text):
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        return text.strip()

    def get_response(self, user_input):

        text = self.preprocess(user_input)
        words = set(text.split())

        if not text:
            return "Please enter something."

        if words.intersection({"hello", "hi", "hey"}):
            category = "greeting"

        elif words.intersection({"bye", "goodbye", "exit"}):
            category = "goodbye"

        elif "thank" in words or "thanks" in words:
            category = "thanks"

        elif "name" in words or "who are you" in text:
            category = "name"

        elif "python" in words:
            category = "python"

        elif words.intersection({"help", "support"}):
            category = "help"

        else:
            category = "default"

        return random.choice(self.responses[category])

    def chat(self):

        print("=" * 45)
        print("       WELCOME TO PYTHON CHATBOT")
        print("=" * 45)

        print("Type 'bye' to exit the chatbot.\n")

        while True:

            user_input = input("You: ")

            response = self.get_response(user_input)

            print("Bot:", response)

            if self.preprocess(user_input) in {
                "bye", "goodbye", "exit"
            }:
                break


if __name__ == "__main__":

    chatbot = AIChatbot()

    chatbot.chat()

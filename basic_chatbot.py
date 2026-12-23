def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Hello! I am your Python Chatbot.")
    print("You can talk with me.")
    print("Type 'bye' to exit.")
    print("--------------------------------")

    while True:
        user = input("You: ").lower().strip()
        user = user.rstrip("?!., ")

        if user == "hello":
            print("Bot: Hi! Welcome.")

        elif user == "hi":
            print("Bot: Hello! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user in ["what is your name", "what your name"]:
            print("Bot: I am a Python Chatbot.")

        elif user == "who are you":
            print("Bot: I am a simple rule-based chatbot.")

        elif user == "good morning":
            print("Bot: Good morning! Have a nice day.")

        elif user == "good night":
            print("Bot: Good night! Sweet dreams.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            print("Thank you for chatting!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

        print("--------------------------------")


if __name__ == "__main__":
    chatbot()

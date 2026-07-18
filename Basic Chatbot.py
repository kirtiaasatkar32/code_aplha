# Basic Chatbot

def chatbot():
    print("=" * 35)
    print("      SIMPLE CHATBOT")
    print("=" * 35)
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You : ").lower()

        if user == "hello":
            print("Bot : Hi! Welcome.")

        elif user == "how are you":
            print("Bot : I'm fine, thank you!")

        elif user == "what is your name":
            print("Bot : My name is ChatBot.")

        elif user == "who created you":
            print("Bot : I was created using Python.")

        elif user == "thank you":
            print("Bot : You're welcome!")

        elif user == "bye":
            print("Bot : Goodbye! Have a nice day.")
            break

        else:
            print("Bot : Sorry, I don't understand.")

chatbot()
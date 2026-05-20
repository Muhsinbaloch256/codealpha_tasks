def chatbot():

    print("=== Simple Chatbot ===")

    while True:
        print()

        message = input("Enter your message: ").lower()

        if message == "hello":
            print("Bot: Hi!")

        elif message == "how are you":
            print("Bot: I'm fine, thanks!")

        elif message == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: I don't understand.")

chatbot()
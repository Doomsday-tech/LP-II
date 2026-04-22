def chatbot():
    print("Chatbot: Hello! How can I help you today?")

    while True:
        user = input("You: ").lower()

        if "hello" in user:
            print("Chatbot: Hi there!")
        elif "name" in user:
            print("Chatbot: I am your assistant chatbot.")
        elif "course" in user:
            print("Chatbot: You are studying Computer Engineering.")
        elif "bye" in user:
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: Sorry, I didn't understand that.")

chatbot()
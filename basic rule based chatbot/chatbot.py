def chatbot():

    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: You can say hello, how are you, or bye.")

    while True:

        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Chatbot: Hi!")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        else:
            print("Chatbot: I don't understand that. Please try again.")


chatbot()
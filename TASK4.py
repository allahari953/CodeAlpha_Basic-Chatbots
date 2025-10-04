# Simple Rule-Based Chatbot

def chatbot_response(user_input):
    """Return chatbot response based on user input."""
    user_input = user_input.lower()  # normalize input

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you?"
    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing great! How about you?"
    elif "fine" in user_input or "good" in user_input:
        return "That's nice to hear!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn’t understand that."

def main():
    print("Chatbot: Hello! Type 'bye' to end the chat.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Chatbot:", response)
        
        # Exit loop if user says bye
        if "bye" in user_input.lower():
            break

# Run the chatbot
if __name__ == "__main__":
    main()

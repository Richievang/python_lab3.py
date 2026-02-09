def start_chat():
    # 1. Initialize the chat to get the channel object
    channel = initialize_chat()
    print("Chat initialized. Type 'quit' to exit.")

    # 2. Loop to continuously send messages
    while True:
        # 3. Use get_message to get input
        message = get_message()

        if message.lower() == 'quit':
            break

        # 4. Send the message to the channel
        channel.send(message)
        print(f"Sent: {message}")


# Assumed helper functions
def initialize_chat():
    # Placeholder for channel initialization logic
    class Channel:
        def send(self, msg): pass

    return Channel()


def get_message():
    # Placeholder to get input from user
    return input("Enter message: ")

# To run the function
# start_chat()

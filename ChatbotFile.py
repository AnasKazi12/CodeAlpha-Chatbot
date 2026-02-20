# Chatbot (Rule-Based)
# Creating a simple chatbot

# Step 1: Create some responses

responses = {
    "hello": [
        "Hi there!",
        "Hey! How can I help you?",
        "Greetings!"
    ],
    "hi": [
        "Hello!",
        "Hey! How can I help you?",
        "Greetings!"
    ],
    "how are you": [
        "I'm doing great, thank you for asking!",
        "I'm fine!",
    ],
    "name": [
        "I am a chatbot.",
        "You can call me Tyler."
    ],
    "age": [
        "I don't have an age."
    ],
    "weather": [
        "I cannot provide weather updates."
    ],
    "creator": [
        "I was created by Anas Kazi who is a developer.",
        "A programmer brought me to life!"
    ],
    "thanks": [
        "You're welcome!",
        "No problem!",
        "Glad to help!"
    ],
    "bye": [
        "Goodbye!",
        "See you later!",
        "It was nice talking to you!"
    ],
    "quit": [
        "Goodbye, see you later!",
        "It was nice chatting to you!"
    ]
}

default_responses = [
    "I'm not sure about that.",
    "Can you elaborate more?",
    "Please rephrase that.",
    "I don't understand."
]


# Step 2: Create a function which
# - accepts user input as argument
# - matches question with responses
# - returns the response

import random

def get_response(user_input):
    # Check the user input for keywords
    # and return a random associated response

    user_input_lower = user_input.lower()

    # Iterate through defined keywords
    for keyword, possible_responses in responses.items():
        if keyword in user_input_lower:
            return random.choice(possible_responses)

    # If no keyword is found
    return random.choice(default_responses)


# Step 3: Create function which
# - takes input from user
# - handles 'exit' scenario
# - call step 2 function when required

def start_simple_chatbot():
    print("Welcome! I am very simple rule based chatbot (Tyler).")
    print("Type 'bye' or 'quit' to end this conversation.")
    print("-" * 50)

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["bye", "quit"]:
            print("Goodbye! Have a nice day!")
            break

        # Get and print the chatbot response
        response = get_response(user_input)
        print(f"Chatbot: {response}")


# Run the chatbot
start_simple_chatbot()
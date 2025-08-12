user_name = ""
known_questions = {
    "hello": "Hi! What's your name?",
    "hi": "Hello! What's your name?",
    "how are you": "I'm a bot, but I'm doing fine!"
}

print("Bot: Hello! Type 'exit' or 'bye' to stop chatting.")

while True:
    user_input = input("You: ").lower()

    if user_input ==("exit" or "bye"):
        print("Bot: Good Bye! ,see you soon")
        break

    # Save name
    if "my name is" in user_input:
        user_name = user_input.split("my name is")[-1].strip().capitalize()
        print("Bot: Nice to meet you, " + user_name + "!")
        continue

    # Math: add
    if "add" in user_input and "and" in user_input:
        parts = user_input.split()
        try:
            num1 = int(parts[parts.index("add") + 1])
            num2 = int(parts[parts.index("and") + 1])
            print("Bot: The result is:", num1 + num2)
        except:
            print("Bot: I couldn't understand the numbers.")
        continue

    # Math: subtract
    if "subtract" in user_input and "from" in user_input:
        parts = user_input.split()
        try:
            num1 = int(parts[parts.index("subtract") + 1])
            num2 = int(parts[parts.index("from") + 1])
            print("Bot: The result is:", num2 - num1)
        except:
            print("Bot: I couldn't understand the numbers.")
        continue

    # Known questions
    if user_input in known_questions:
        print("Bot:", known_questions[user_input])
    else:
        print("Bot: I don't understand that.")

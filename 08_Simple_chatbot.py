# Task 8: Simple Chatbot

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    u = input("You: ").lower()

    if u in ["hi", "hello"]:
        print("Chatbot: Hi there! How can I help you?")
    elif u in ["how are you", "how are you?"]:
        print("Chatbot: I'm just a program, but I'm doing great!")
    elif u in ["what is your name", "who are you"]:
        print("Chatbot: I'm a simple chatbot created in Python.")
    elif u in ["what can you do", "your features"]:
        print("Chatbot: I can answer simple questions, chat with you, and help practice Python basics.")

    elif u in ["tell me a joke", "joke"]:
        print("Chatbot: Why don’t programmers like nature? It has too many bugs!")

    elif u in ["what is python", "python"]:
        print("Chatbot: Python is a popular programming language known for simplicity and versatility.")

    elif u in ["who created you", "creator"]:
        print("Chatbot: I was created as a simple Python project by a learner like you!")

    elif u in ["time", "current time"]:
        import datetime
        now = datetime.datetime.now()
        print("Chatbot: Current time is", now.strftime("%H:%M:%S"))

    elif u in ["date", "today's date"]:
        import datetime
        today = datetime.date.today()
        print("Chatbot: Today's date is", today.strftime("%d-%m-%Y"))

    elif u in ["help", "options"]:
        print("Chatbot: You can ask me about jokes, Python, time, date, or just say hello.")
    elif u == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break
    else:
        print("Chatbot: Sorry, I don't understand that.")
    
import pyfiglet
import datetime

# Banner
banner = pyfiglet.figlet_format("Offline Chatbot")
print(banner)
print("Type 'exit' to quit\n")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif "your name" in user_input:
        return "I am an Offline AI Chatbot 🤖"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    elif "time" in user_input:
        return datetime.datetime.now().strftime("Current time is %H:%M:%S")

    elif "date" in user_input:
        return datetime.datetime.now().strftime("Today's date is %d-%m-%Y")

    elif "help" in user_input:
        return "I can chat, tell time/date, and answer basic questions."

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day 👋"

    else:
        return "Sorry, I didn't understand that. Try asking something else."

# Chat loop
while True:
    user_input = input(">> ")

    if user_input.lower() == "exit":
        print("Goodbye 👋")
        break

    response = chatbot_response(user_input)
    print("Bot:", response)

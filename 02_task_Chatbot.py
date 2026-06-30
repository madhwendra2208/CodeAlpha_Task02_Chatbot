# Basic Chatboat
print("|-----------------------------------|")
print("|  Welcome to rule based chatboat   |")
print("|-----------------------------------|")

def chatbot(user_enter):

    user_enter = user_enter.lower()

    if (user_enter == "hello"):
        return "hi, how can i help you?"
    
    elif (user_enter == "hi"):
        return "hello, Nice to meet you"
    
    elif (user_enter == "how are you"):
        return "I'm fine, thanks! How are you?"

    elif (user_enter == "what is your name"):
        return "My name is ChatBot."

    elif (user_enter  == "what can you do"):
        return "I can answer simple predefined questions."

    elif (user_enter == "bye"):
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand."
    

print("|-----------------------------------|")
print("|      Type 'bye' to exit.          |")
print("|-----------------------------------|")
    
while True:

    user = input("you : ")

    response = chatbot(user) 

    print("Bot : ",response )

    if user.lower() == "bye":
        break
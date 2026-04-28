from google import genai
#Object to store the Ai service
client = genai.Client(api_key="key")
#Chatbots logic with three variables as definitions (username, user_input,logged_in)
def smartchatbot_logic(username, user_input,logged_in):
    #Ai model iam using
    model="gemini-3-flash-preview"
    #Object chat where it stores the chat data
    chat = client.chats.create(model=model)
    #Checks for anonymous users and doesn't create a file to keep history
    #Simple input output
    if not logged_in:
        response = chat.send_message(user_input)
        return response.text
    #When user is logged in creates a file to store the chat
    filename = f"{username}.txt"

    #Loads the history by storing inside the local list "history" with try to catch the FileNotFound error
    history = []
    try:
        with open(filename, "r") as f:
            history = f.readlines()
    except FileNotFoundError:
        open(filename, "w").close()

    #Replay history by "feeding" the AI the previous user inputs from its saved file
    for line in history:
        if line.startswith("You:"):
            msg = line.replace("You:", "").strip()
            chat.send_message(msg)
    #Create response object with the AI's response
    response = chat.send_message(user_input)
    #Updates in the users file the new conversation
    with open(filename, "a") as f:
        f.write(f"You: {user_input}\nBot: {response.text}\n\n")
    #Returns the response
    return response.text
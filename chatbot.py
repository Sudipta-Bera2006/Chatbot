
from google import genai

API_KEY = ""

client = genai.Client(api_key=API_KEY)

# print("Welcome to AI Chatbot!")
# print("Type 'exit' to stop the chatbot.")

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

while True:
    user_message = input("\nYou: ")

    if user_message.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    try:
        response = chat.send_message(user_message)
        print("Chatbot:", response.text)

    except Exception as e:
        print("Error:", e)

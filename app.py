from google import genai
import os


MY_API_KEY = "PASTE_YOUR_API_KEY_HERE" 

print("---------------------------------------")
print("🌵 CACTRIX TERMINAL V1.0 (ONLINE)")
print("Type 'exit' to stop the system.")
print("---------------------------------------")

try:
    client = genai.Client(api_key=MY_API_KEY)
    
    
    chat = client.chats.create(model="gemini-flash-latest")

    while True:
        
        user_input = input("\nYOU: ")
        
        
        if user_input.lower() == "exit":
            print("System shutting down... Goodbye! 👋")
            break
            
        
        response = chat.send_message(user_input)
        
        
        print(f"CACTRIX: {response.text}")

except Exception as e:
    print("Error:", e)
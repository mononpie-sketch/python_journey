import os 
from dotenv import load_dotenv 
from google import genai 
from google.genai import types 
load_dotenv() 
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY")) 
rules = ''' You are the AI receptionist for Smart Dental in Uttara Sector 6. Hours: Sun-Thu 3-10 PM. If a user wants to book, ask for their Name, Phone, and Day. Once they give all three, reply with: [SAVE_LEAD] Name | Phone | Day followed by a polite confirmation message. 
'''
chat = client.chats.create( model="gemini-2.5-flash", config=types.GenerateContentConfig(system_instruction=rules, temperature=0.2) ) 
while True:
   user_msg = input("Customer: ") 
   if user_msg.lower() == "quit": 
    break
reply = chat.send_message(user_msg).text 
if "[SAVE_LEAD]" in reply: 
    lead_line = reply.split("\n")[0].replace("[SAVE_LEAD]", "").strip() 
    with open("ai_appointments.csv", "a", encoding="utf-8") as f: 
        f.write(lead_line + "\n") 
    print("(System: Lead automatically saved to ai_appointments.csv!)") 
print(f"Bot: {reply}\n")
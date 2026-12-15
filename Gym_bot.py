#Sample code of me learning to using dictionaries and conditions
print("===WELCOME TO THE GYM OF FUTURE BANGLADESH===")
print("Type 'quit' to end program as your wish ")

services = {
    "yoga": 90,
    "deadlift": 200,
    "massaging": 150 ,
    "cardio": 100 

}

captured_leads = []
print("We off the following recreational facilities:", list(services.keys()))
while True:
   msg = input("BODYBUILDER: ").lower().strip()
   if "quit" in msg:
      print("Thank you for your time , Goodbye ... BD GYM ")
      break
   elif msg in services:
      print(f"The choice of {msg} costs ${services[msg]}.")
      name = input("Please enter your name as quota if you finalized:  ")
      captured_leads.append(name)
      email = input("Personal email please:  ")
      captured_leads.append(email)
      print("Thanks for your info , otp in your email within 5 minutes")
      
   elif "time" in msg or "hours" in msg:
      print("We are open from 10am to 10pm , open in all WORKING DAYS , WEEKENDS CLOSED. ")

   elif "query" in msg:
      print("we are connecting you to human agent within 5 minutes")
            
            

   else:
      print("please choose a service :", list(services.keys()))



     



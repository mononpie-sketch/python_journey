def save_appointment(name , day , number):
    with open("appointment.csv" , "a" , encoding="utf-8") as file:
       file.write(f"{name} , {day}, {number}")
       print(f"thanks {name} for sharing your date {day} and number {number}")
       print(f"{name} , an otp is coming to your number which is {number}")

while True:
 

  print("===Welcome Gemhelp booking===(TYPE QUIT TO END PROGRAMS)")
  msg = input("customer: ")
  if "hours" in msg or "time" in msg:
     print("We are open from 10 am to 5 pm")

  elif "days" in msg:
    print("We are open from Sunday to Thursday")
  elif "quit" in msg:
    print("Goodbye , see you again")
    break
  elif "booking" in msg or "appointment" in msg:
     name = input("Enter your name :  ")
     date = input("Enter your date :  ")
     number = input("Enter your number : ")
     save_appointment(name, date , number)
     break
  else:
     print("we are extremely sorry , we could not intrepret your demand , We are connecting you to a human agent ")
     print(".")
     print("..")
     print("...")
     print("....")
     break


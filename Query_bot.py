case=input("Enter the query as input:".lower())
print("--------------------------QUERY BOT------------------------------")
while(True):
    if(case=="Bus"):
        print("Bot:Apply for a bus pass at the transport office")
        break
    elif(case=="Library"):
        print("Bot:The library is open from 8.30 to 6 pm,monday to saturday")
        break
    elif(case=="Bye"):
       print("Bye!!") 
       break
    else:
        print("Bot:I do not know.please contact at office")
        break
print("--------------------------THANK YOU-----------------------------")
        
while(True):
    print("--------------------------QUERY BOT------------------------------")
    case=input("Enter the query as input:").lower()
    if(case=="bus"):
        print("Bot:Apply for a bus pass at the transport office")
    elif(case=="library"):
        print("Bot:The library is open from 8.30 to 6 pm,monday to saturday")
    elif(case=="bye"):
       print("Bye!!") 
       break
    else:
        print("Bot:I do not know.please contact at office")
print("--------------------------THANK YOU-----------------------------")
        
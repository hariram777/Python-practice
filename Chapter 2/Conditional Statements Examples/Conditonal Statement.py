age=int(input("Enter your age : "))
votercard=input("did u have your voter ID :").lower()


if(age>=18):
    
    if (votercard == "yes"):
        print("you are eligible for vote")
    else:
        print("you are not eligible for vote")

else:
    print("You are not eligible for vote")




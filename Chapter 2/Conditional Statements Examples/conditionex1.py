
marks=int(input("Enter your marks : "))

if(marks>=90):
    print("u got A+ grade")
elif(marks<=89 and marks>=80):
    print("u got A grade")
elif(marks<=79 and marks>=70):
    print("u got B grade")
elif(marks<=69 and marks>=60):
    print("u got C grade")
elif(marks<=59 and marks>=50):
    print("u got D grade")
elif(marks<=49 and marks>=40):
    print("u got E grade")
else:
    print("Fail")
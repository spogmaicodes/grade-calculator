#Grade Calculator

name=input("Enter your name: ")
marks=int(input("Enter your marks: "))
if marks>=0 and marks<=100:
    print("Valid Marks.")

    if marks>=80:
        print("You got: A+")
    elif marks>=60:
        print("You got: B")
    elif marks>=40:
        print("You got: C")
    elif marks>=33:
        print("You got: D")
    else:
        print("Failed. \nYou did not clear the exam")
else:
    print("Invalid Marks. Try Again.")
input("Press Enter to exit...")

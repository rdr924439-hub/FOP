q="yes"
i=1
while q=="yes":
    d=int(input("Enter department code: "))
    y=int(input("Enter year of enrollment: "))
    print("Your roll number is:",str(d//10)+str(y%10)+str(i))
    i+=1
    q=input("Do you want to continue: ")

n=input("Enter your name: ")
l=len(n)
dob=input("Enter your date of birth in DD-MM-YY format: ")
year=dob[8:11]
day=int(dob[0:2])
f=n[:3].upper()
day=int(day)
sum=(day//10)+(day%10)
print("Password is ",f+year+str(l)+str(sum))

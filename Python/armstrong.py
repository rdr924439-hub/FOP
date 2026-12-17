n=int(input("Enter a number: "))
digit=int(len(str(n)))
num=n
sum=0
while(n>0):
    r=n%10
    sum=sum+(r**digit)
    n=n//10
if(sum==num):
    print("Armstrong number")
else:
    print("Not an Armstrong number")
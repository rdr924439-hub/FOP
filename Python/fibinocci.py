f1=0
f2=1
n=int(input("Enter the number limit: "))
print("0\n1")
for i in range(2,n):
    f3=f1+f2
    print(f3)
    f1=f2
    f2=f3
    i+=1




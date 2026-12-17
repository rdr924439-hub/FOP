d1={}
d2={}
n=int(input("Enter the number of input for first dictionary: "))
for i in range(n):
    k=input("Enter the key: ")
    c=input("enter the content: ")
    d1[k]=c
n=int(input("Enter the number of input for second dictionary: "))
for i in range(n):
    k=input("Enter the key: ")
    c=input("enter the content: ")
    d2[k]=c
if(d1==d2):
    print("Both dictionary are equal")
else:
    print("not equal")
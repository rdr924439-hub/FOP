d1={}
d2={}
n1=int(input("Enter the no. of elements in dictioney 1: "))
n2=int(input("Enter the no. of elements in dictioney 2: "))
for i in range(n1):
    s=input("Enter the key: ")
    c=input("Content: ")
    d1[s]=c
for i in range(n2):
    s=input("Enter the key: ")
    c=input("Content: ")
    d2[s]=c
d1.update(d2)
print(d1)

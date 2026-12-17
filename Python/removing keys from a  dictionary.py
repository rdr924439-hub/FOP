d={}
n=int(input("Enter a number: "))
for i in range(n):
    s=input("Enter the content: ")
    c=input("Enter the contens: ")
    d[s]=c
s=input("Enter a key to be deleted: ")
if s in d.keys():
    del(d[s])
    print(d)
else:
    print("Key not found")
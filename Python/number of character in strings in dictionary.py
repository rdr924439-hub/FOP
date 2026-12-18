d={}
a=input("Enter a string: ").lower()
b=[]
for i in a:
    if i not in b:
        b.append(i)
        d[i]=a.count(i)
print(d)



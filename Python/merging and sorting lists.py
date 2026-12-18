a=[]
b=[]
n=int(input("Enter the number of elements in the list: "))
for i in range(n):
    element=int(input("Enter element: "))
    a.append(element)
m=int(input("Enter the number of elements in the second list: "))
for i in range(m): 
    element=int(input("Enter element: "))
    b.append(element)
c=a+b
c=sorted(c)
i = 0
while i < len(c) - 1:
    if c[i] == c[i + 1]:
        c.pop(i + 1)
        i+=1
    else:
        i+=1
print("The merged and sorted list is:",c)
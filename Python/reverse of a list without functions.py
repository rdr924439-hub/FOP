a=[]
b=[]
n=int(input("Enter the number of elements in the list: "))
for i in range(n):
    element=int(input("Enter element : "))
    a.append(element)
for i in range(n-1,-1,-1):
    b.append(a[i])
print("The reversed list is:",b)
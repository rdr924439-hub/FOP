a=[]
n=int(input("Enter the number of elements in the list: "))
for i in range(n): 
    element=int(input("Enter element : "))
    a.append(element)
k=int(input("Enter the number of positions to rotate the list: "))
if k>n:
    print("The number of positions to rotate the list cannot be greater than the number of elements in the list.")
else:
    for i in range(k):
        a.append(a[0])
        a.pop(0)
    print("The rotated list is:",a)
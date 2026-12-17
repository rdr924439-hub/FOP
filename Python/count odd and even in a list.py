a=[]
odd=0
eve=0
n=int(input("Enter the number of elements in the list: "))
for i in range(n):
    element=int(input("Enter element: "))
    a.append(element)
    if element%2==0:
        eve+=1
    else:
        odd+=1
print("The list is:",a)
print("The number of even elements in the list is:",eve)
print("The number of odd elements in the list is:",odd)

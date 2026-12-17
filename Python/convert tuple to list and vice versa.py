a=()
n=int(input("Enter the number of elements in the tuple: "))
for i in range(n):
    element=int(input("Enter element : "))
    a+=(element,)
b=[]
for i in range(0,n):
    b.append(a[i])
print("The list is:",b)
p=int(input("Enter a number to be added: "))
b.append(p)
for i in range(n):
    a+=(b[i],)
print("The tuple is:",a)
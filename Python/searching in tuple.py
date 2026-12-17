a=()
n=int(input("Enter the number of elements in the tuple: "))
for i in range(n):
    element=int(input("Enter element : "))
    a+=(element,)
q=int(input("Enter the number to be searched in the tuple: "))
for i in range(n):
    if a[i]==q:
        print("The number is present in the tuple")
        break
else:
    print("The number is not present in the tuple")
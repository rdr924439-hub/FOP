
a = []
n = int(input("Enter the number of elements in the list: "))

for i in range(n):
    element = int(input("Enter element: "))
    a.append(element)

i = 0
while i < len(a) - 1:
    d = a[i]
    j = i + 1

    while j < len(a):
        if d == a[j]:
            a.pop(j)
        else:
            j += 1
    i += 1

print("The list after removing duplicates is:", a)

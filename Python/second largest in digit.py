n=int(input("Enter a number:"))
large=0
for i in str(n):
    if int(i)>large:
        large=int(i)
index=str(n).index(str(large))
ss= str(n)[:index]+str(n)[index+1:]
large=0
for i in ss:
    if int(i)>large:
        large=int(i)
print("The second largest digit is:",large)
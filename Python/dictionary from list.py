d={}
k=eval(input("Enter the key list"))
c=eval(input("Enter the content list: "))
if(len(k)==len(c)):
    for i in range(0,len(k)):
        d[k[i]]=c[i]
    print(d)
else:
    print("operation not possible")
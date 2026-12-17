n=int(input("Enter the number of rows for the diamond: "))
for i in range(1,n+1):
    print("")
    for j in range(n+2):
        print("",end="\t")
        if(j==n-i):
            for k in range(i+(i-1)):
                if k==0:
                    print("*",end="\t")
                elif k==((i+(i-1))-1):
                    print("*")
                else:
                    print("",end="\t")
for i in range(n-1,0,-1):
    print("")
    for j in range(n+2):
        print("",end="\t")
        if(j==n-i):
            for k in range(i+(i-1)):
                if k==0:
                    print("*",end="\t")
                elif k==((i+(i-1))-1):
                    print("*")
                else:
                    print("",end="\t")
n=int(input("Enter the length of the pattern: "))
for i in range(1,n+1):
    print("")
    for j in range(n+2):
        print("",end="\t")
        if(j==n-i):
         for k in range(i+(i-1)):
          print("*",end="\t")
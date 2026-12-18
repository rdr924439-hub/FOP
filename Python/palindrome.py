rev=0
n=int(input("Enter a number: "))
num=n
for i in range(0,len(str(n))):
    rem=n%10
    rev=(rev*10)+rem
    n=n//10
    i+=1
if(rev==num):
  print(num,"is palindrome")
else:
    print(num,"is not palindrome")
   

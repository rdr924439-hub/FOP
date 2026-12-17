a=5000
i=0
print("Welcome to the ATM Simulation")
pin=int(input("Enter your PIN : "))
if(pin!=200820):
    print("Invalid PIN")
else:
    print("PIN accepted")
    while(i!=4):
     print("Select an option:")
     print("1. Check Balance")
     print("2. Withdraw Money")
     print("3. Deposit Money")
     print("4. Exit")
     i=int(input("Enter your choice : "))
     if(i>4 or i<1):
       print("Invalid choice")
     elif(i==1):
       print("Your balance is : ",a)
     elif(i==2):
          b=int(input("Enter the amount to withdraw : "))
          if(b>a ):
           print("Insufficient balance")
          elif(b<0 or b==0):
           print("Invalid amount")
          elif(b>0 and b<=a):
           print("Withdrawal successful")
           a=a-b
          print("Your balance is : ",a)
     elif(i==3):
          c=int(input("Enter the amount to deposit : "))
          if(c<0 or c==0):
            print("Invalid amount")
          else:
             a=a+c
             print("Your balance is : ",a)
     elif(i==4):
          print("Thank you for using the ATM")
          break
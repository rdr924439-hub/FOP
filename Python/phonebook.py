d={"Aby":9964685897,"Ashish Dileep":8281294895, "Rohith":8281315896}
q="N"
print("Phonebook")
print("1.Add contact")
print("2.Delete contact")
print("3.Display all")
print("4.Search contact")
print("5.exit")
while(q=="N"):
     i=int(input("Which function do you want to perform? "))
     if(i==1):
       s=input("Enter the name: ")
       p=int(input("Enter the number: "))
       if (s in d.values() or p in d.keys()):
          print("Name or contact already exists")
       else:
           d[s]=p
     elif(i==2):
         s=input("Enter the name to be deleted: ")
         if(s not in d.keys()):
          print("Contact doesn't exist")
         else:
          del(d[s])
     elif(i==3):
          print(d)
     elif(i==4):
         s=input("Enter the Name or number: ")
         if s in d.keys():
            print("contact exists",s,":",d[s])
         elif(int(s) in d.values()):
             print("Contact exists")
         else:
             print("Contact doesn't exists")
     elif(i==5):
            q="S"
     else:
         print("Invalid operation")



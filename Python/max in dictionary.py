d={}
print("Enter details of 5 students")
for i in range(0,5):
    s=input("Enter the student name")
    m=int(input("Enter the mark"))
    d[s]=m
big=max(d,key=d.get)
print("The biggest is",big,":",d[big])
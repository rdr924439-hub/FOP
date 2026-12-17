s=input("Enter a string: ")
simp=""
for i in range(len(s)):
    ch=s[i]
    if ch not in simp:
     simp= simp+s[i]+str(s.count(s[i]))
print("Simplified string is:", simp)

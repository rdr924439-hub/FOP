s=input("Enter a string: ")
freq={}
dc=""
for i in range(len(s)):
    if s[i] not in dc:
        freq[s[i]] = s.count(s[i])
        dc += s[i]
print(freq)
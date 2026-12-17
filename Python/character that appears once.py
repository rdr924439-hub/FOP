
text = input("Enter a string: ")
frequency = {}
for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
for index in range(len(text)):
    char = text[index]

    if frequency[char] == 1:
        print((char, index))
        break
else:
    print(-1)

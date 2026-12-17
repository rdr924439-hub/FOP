d = {}
dv = {}

n = int(input("Enter the no. of limits: "))
for i in range(n):
    key = input("Enter the content: ")
    value = input("Enter the content: ")
    d[key] = value
    dv[value] = key

q = input("Sort using keys or values???(key/value) ").strip().lower()

if q == "value":
    result = dict(sorted(dv.items(), key=lambda item: item[0]))
elif q == "key":
    result = dict(sorted(d.items(), key=lambda item: item[0]))
else:
    print("invalid input")
    raise SystemExit

print("Sorted dictionary is")
print(result)



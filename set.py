set1 = {1, 2, 3, 4}
print(set1)



set1 = set()
print(set1)
set1 = set("GeeksForGeeks")
print(set1)
set1 = set(["Geeks", "For", "Geeks"])
print(set1)
tup = ("Geeks", "for", "Geeks")
print(set(tup))
d = {"Geeks": 1, "for": 2, "Geeks": 3}
print(set(d))


set1 = {1, 2, 3}
set1.add(4)
set1.update([5, 6])
print(set1)



set1 = set(["Geeks", "For", "Geeks."])
for i in set1:
    print(i, end=" ")
print("Geeks" in set1)



set1 = {1, 2, 3, 4, 5}
set1.remove(3)
print(set1)
set1.discard(4)
print(set1)  
set1.discard(10)  # No error raised
print(set1)



set1 = {1, 2, 3, 4, 5}
val = set1.pop()
print(val)
print(set1)



set1 = {1, 2, 3, 4, 5}
set1.clear()
print(set1)



fset = frozenset([1, 2, 3, 4, 5])
print(fset)  
set1 = {3, 1, 4, 1, 5}
fset = frozenset(set1)
print(fset)



li = [1, 2, 3, 3, 4, 5, 5, 6, 2]
set1 = set(li)
print(set1)
s = "GeeksforGeeks"
set1 = set(s)
print(set1)
d = {1: "One", 2: "Two", 3: "Three"}
set1 = set(d)
print(set1)

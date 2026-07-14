#dictionary

d1 = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
print(d1)
d2 = dict(a = "Geeks", b = "for", c = "Geeks")
print(d2)


d = { "name": "Prajjwal", 1: "Python", (1, 2): [1,2,4] }
print(d["name"])
print(d.get("name"))



d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
d["age"] = 22
d[1] = "Python dict"
print(d)



d = {1: 'Geeks', 2: 'For', 3: 'Geeks', 'age':22}
del d["age"]
print(d)
val = d.pop(1)
print(val)
key, val = d.popitem()
print(f"Key: {key}, Value: {val}")
d.clear()
print(d)


d = {1: 'Geeks', 2: 'For', 'age':22}
for key in d:
    print(key)
for value in d.values():
    print(value)
for key, value in d.items():
    print(f"{key}: {value}")



d = {1: 'Geeks', 2: 'For',
        3: {'A': 'Welcome', 'B': 'To', 'C': 'Geeks'}}

print(d)

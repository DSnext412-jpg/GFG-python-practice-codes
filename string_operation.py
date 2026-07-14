# string operation
s="dipak sonawane"
print(s[1:4])
print(s[:3])
print(s[6:])
print(s[::-1])
print(s[0::])


s="python"
for char in s:
    print(char)

s="sonawane"
s="hello "+s[0:]
print(s)


s="dipak"
del s

s="hello dipak"
s1="H"+s[1:]
s2=s.replace("dipak","sonawane")
print(s1)
print(s2)


s="what is lenght"
print(len(s))


s="hello world"
print(s.upper())
print(s.lower())


s="    dipak     "
print(s.strip())


s1='dipak'
s2='pro'
print(s1+" "+s2)


s="dipak"
print(s*3)


name="dipak"
age=20
print(f"Name:{name} ,Age:{age}")


s="My name is {} and I am {} year old.".format('dipak',20)
print(s)


s="dipak is pro bro"
print('dipak' in s)
print('go' in s)

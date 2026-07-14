#Array

a = [1, "Hello", [3.14, "world"]]
a.append(2)
print(a)



import numpy as np
a = np.array([1, 2, 3, 4])
print(a * 2)  
res = np.array([[1, 2], [3, 4]])
print(res * 2)



import array as arr
a = arr.array('i', [1, 2, 3])
print(a[0])
a.append(5)
print(a)



import array as arr
a = arr.array('i', [1, 2, 3])
for i in range(0, 3):
    print(a[i], end=" ")




import array as arr
a = arr.array('i', [1, 2, 3])
print(*a)
a.insert(1, 4)  # Insert 4 at index 1
print(*a)




import array as arr
a = arr.array('i', [1, 2, 3, 4, 5, 6])
print(a[0])
print(a[3])
b = arr.array('d', [2.5, 3.2, 3.3])
print(b[1])
print(b[2])



import array
a = array.array('i', [1, 2, 3, 1, 5])
a.remove(1)
print(a)
a.pop(2)
print(a)



import array as arr
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
b = arr.array('i', a)
res = a[3:8]
print(res)
res = a[5:]
print(res)
res = a[:]
print(res)



import array
a = array.array('i', [1, 2, 3, 1, 2, 5])
print(a.index(2))
print(a.index(1))



import array
a = array.array('i', [1, 2, 3, 1, 2, 5])
a[2] = 6
print(a)
a[4] = 8
print(a)




import array
a = array.array('i', [1, 2, 3, 4, 2, 5, 2])
count = a.count(2)
print(count)



import array
a = array.array('i', [1, 2, 3, 4, 5])
a.reverse()
print(*a)




import array as arr 
a = arr.array('i', [1, 2, 3,4,5])
a.extend([6,7,8,9,10])
print(a)




from collections import deque 
de = deque(['name','age','DOB'])  
print(de)




from collections import deque
dq = deque([10, 20, 30])
dq.append(40)  
dq.appendleft(5)  
dq.extend([50, 60, 70]) 
print("After extend([50, 60, 70]):", dq)
dq.extendleft([0, 5])  
print("After extendleft([0, 5]):", dq)
dq.remove(20)
print("After remove(20):", dq)
dq.pop()dq.popleft()  
print("After pop and popleft:", dq)
print("After clear():", dq)






import collections
dq = collections.deque([1, 2, 3, 3, 4, 2, 4])
print(dq[0])  
print(dq[-1]) 
print(len(dq))





from collections import deque
dq = deque([10, 20, 30, 40, 50, 20, 30, 20])
print(dq.count(20)) 
print(dq.count(30)) 
dq.rotate(2)  
print(dq)
dq.rotate(-3) 
print(dq)
dq.reverse()
print(dq)

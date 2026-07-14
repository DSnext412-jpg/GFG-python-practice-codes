from collections import Counter
num = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
cnt = Counter(num)
print(cnt)



from collections import Counter
ctr1 = Counter([1, 2, 2, 3, 3, 3])
ctr2 = Counter({1: 2, 2: 3, 3: 1}) 
ctr3 = Counter('hello') 
print(ctr1)
print(ctr2)
print(ctr3)



from collections import Counter
ctr = Counter([1, 2, 2, 3, 3, 3])
print(ctr[1])  
print(ctr[2])  
print(ctr[3])  
print(ctr[4])



from collections import Counter
ctr = Counter([1, 2, 2])
ctr.update([2, 3, 3, 3])
print(ctr)



from collections import Counter
ctr = Counter([1, 2, 2, 3, 3, 3])
items = list(ctr.elements())
print(items)



from collections import Counter
ctr = Counter([1, 2, 2, 3, 3, 3])
common = ctr.most_common(2)
print(common)



from collections import Counter
ctr = Counter([1, 2, 2])

ctr[2] += 1
ctr[3] += 1
print(ctr)



from collections import Counter
ctr = Counter([1, 2, 2, 3, 3, 3])
ctr.subtract([2, 3, 3])
print(ctr)



from collections import Counter
ctr1 = Counter([1, 2, 2, 3])
ctr2 = Counter([2, 3, 3, 4])

print(ctr1 + ctr2)   
print(ctr1 - ctr2)    
print(ctr1 & ctr2)   
print(ctr1 | ctr2)

import array
 
arr= array.array('i',[1, 2, 3, 1, 5])
print ("The new created array is : ",end="")
for i in range (0,5):
    print (arr[i],end=" ")
 
print("\r")
 
arr.remove(1)
 
print ("The array after removing is : ",end="")
for i in range (len(arr)):
    print (arr[i],end=" ")

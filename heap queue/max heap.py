import heapq  
nums = [10, 20, 15, 30, 40]  

max_heap = [-n for n in nums]  
heapq.heapify(max_heap)  

print("Largest element:", -max_heap[0])

#Given a number n, find the value of n raised to the power of its own reverse.

def reverseexponentiation(self, n):
        # code here
        i=int(str(n)[::-1])
        return n**i

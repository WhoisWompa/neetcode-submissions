import math

class Solution:
    def climbStairs(self, n: int) -> int:
        i = 0
        total = 0
        while n-i >= i:
            j = n-2*i
            distinct_position = math.factorial(i+j)/(math.factorial(j)*math.factorial(i))
            total+=distinct_position
            i+=1

        
        return int(total)
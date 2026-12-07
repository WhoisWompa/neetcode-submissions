class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        if amount<min(coins):
            return -1
        visited = [0]
        count = 0
        lis=[0]
        while lis:
            new_lis = []
            for total in lis:
                for coin in coins:
                    new_total = total+coin
                    if new_total<=amount and new_total not in visited:
                        new_lis.append(new_total)
                        visited.append(new_total)
            count+=1
            if amount in new_lis:
                return count 
            lis = new_lis
        
        return -1
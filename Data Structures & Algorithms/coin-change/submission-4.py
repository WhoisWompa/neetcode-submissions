class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        cases = {0:0}
        cur_amt = 0
        while cur_amt<amount:
            possible = []
            cur_amt+=1
            for coin in coins:
                 if cur_amt-coin in cases:
                    possible.append(cases[cur_amt-coin]+1)

            if possible:
                cases[cur_amt] = min(possible)
        
        return cases.get(amount, -1)
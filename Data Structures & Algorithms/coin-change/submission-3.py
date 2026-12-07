class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        if amount < min(coins):
            return -1
        cur_amt = 0
        count = 0
        cases = {cur_amt : count}
        while cur_amt<amount:
            potential = []
            cur_amt+=1
            for coin in coins:
                 potential_amt = cur_amt - coin
                 potential.append(potential_amt)

            all_potential_cases = []
            for past_amt,number_of_coins in cases.items():
                if past_amt in potential:
                    all_potential_cases.append(number_of_coins)

            if len(all_potential_cases)!=0:
                cases[cur_amt] = min(all_potential_cases)+1
        
        if amount in cases:
            return cases[amount]
        else:
            return -1

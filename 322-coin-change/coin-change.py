class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        
        builder = [0]
        for i in range(1,amount+1):
            lowest = math.inf
            for coin in coins:
                if i-coin >= 0: 
                    lowest = min(lowest, builder[i-coin])
            builder.append(lowest+1)
        return builder[len(builder)-1] if builder[len(builder)-1] != math.inf else -1
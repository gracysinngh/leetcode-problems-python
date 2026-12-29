class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        max_wealth = 0

        for customer in accounts:
            total = 0

            for bank in customer:
                total += bank

            max_wealth = max(max_wealth, total)

        return max_wealth
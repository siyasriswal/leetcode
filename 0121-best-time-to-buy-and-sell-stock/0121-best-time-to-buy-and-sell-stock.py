class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices:
            return 0
        minp=prices[0]
        maxx=0
        for price in prices:
            if price<minp:
                minp=price
            profit=price-minp
            if profit>maxx:
                maxx=profit
        return maxx
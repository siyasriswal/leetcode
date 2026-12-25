
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        f = {}

        for x in nums:
            f[x] = f.get(x, 0) + 1

        for x in f:
            if f[x] == 1:
                return x  
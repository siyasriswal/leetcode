class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
      
        f = {}

        for x in nums:
            f[x] = f.get(x, 0) + 1
        result = [num for num, count in f.items() if count == 1]
        return result
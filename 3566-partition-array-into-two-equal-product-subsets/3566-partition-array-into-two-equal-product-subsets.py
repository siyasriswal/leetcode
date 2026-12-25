from typing import List

class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        n = len(nums)

        def dfs(i, prod_a, prod_b, count_a):
            if i == n:
                return 0 < count_a < n and prod_a == prod_b == target

            x = nums[i]
            return (
                dfs(i + 1, prod_a * x, prod_b, count_a + 1)
                or dfs(i + 1, prod_a, prod_b * x, count_a)
            )

        return dfs(0, 1, 1, 0)
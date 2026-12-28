class Solution:
    def findLHS(self, nums: list[int]) -> int:
        nums.sort()
        a=0
        left=0
        for right in range(len(nums)):
            while nums[right]-nums[left]>1:
                left+=1
            if nums[right]-nums[left]==1:
                a=max(a,right-left+1)
        return a





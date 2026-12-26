class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:

        minsum=maxsum=maxcu=mincu=0
        for i in range(len(nums)):
            maxcu=max(0,maxcu+nums[i])
            mincu=min(0,mincu+nums[i])
            maxsum=max(maxsum,maxcu)
            minsum=min(minsum,mincu)
        return max(maxsum,abs(minsum))
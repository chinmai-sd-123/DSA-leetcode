class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        
        l, z, maximum= 0, 0, 0
        for r in range(len(nums)):
            if nums[r]==0:
                z+=1
            while z>k:
                if nums[l]==0:
                    z-=1
                l+=1
            maximum= max(maximum, r-l+1)
        return maximum
    

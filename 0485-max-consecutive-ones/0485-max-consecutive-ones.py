class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # maximum=0
        # for i in range(len(nums)):
        #     count=0
        #     for j in range(i,len(nums)):
        #         if nums[j]==1:
        #             count+=1
        #         else:
        #             break
        #     maximum=max(count, maximum)
        # return maximum
        maximum=0
        count=0
        for num in nums:
            if num==1:
                count+=1
            else:
                count=0
            maximum=max(count, maximum)
        return maximum
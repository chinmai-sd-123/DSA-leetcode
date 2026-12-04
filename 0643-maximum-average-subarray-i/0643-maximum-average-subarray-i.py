class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # maximum=0
        # for i in range(len(nums)-k+1):
        #     total=0
        #     for j in range(i,i+k):
        #         total+=nums[j]
        #     average=total/k
        #     maximum= max(average, maximum)
        # return maximum
        l=0
        maximum=float('-inf')
        total=0
        for r in range(len(nums)):
            total+=nums[r]
            if r-l+1==k:
                average=total/k
                maximum=max(maximum, average)
                total-=nums[l]
                l+=1
        return maximum
            

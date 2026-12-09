class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        # count=0
        # for i in range(len(nums)):
        #     product=1
        #     for j in range(i, len(nums)):
        #         product*=nums[j]
        #         if product<k:
        #             count+=1
        #         else: break
        # return count

        if k<=1:
            return 0
        l=0
        product=1
        count=0
        for r in range(len(nums)):
            product*=nums[r]
            while product>=k:
                product//=nums[l]
                l+=1
            count+=r-l+1
        return count
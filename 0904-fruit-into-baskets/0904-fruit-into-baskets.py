class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        # maximum=0
        # for i in range(len(fruits)):
        #     length=0
        #     f={}
        #     for j in range(i, len(fruits)):
        #         f[fruits[j]]=f.get(fruits[j],0)+1
        #         if len(f)>2:
        #             break
        #     length=j-i+1
        #     maximum=max(length, maximum)
        # return maximum
        l=0
        m=0
        f={}
        maximum=0
        for r in range(len(fruits)):
            f[fruits[r]]=f.get(fruits[r],0)+1
            while len(f)>2:
                f[fruits[l]]-=1

                if f[fruits[l]]==0:
                    del f[fruits[l]]
                l+=1
            length= r-l+1
            maximum=max(length, maximum)
        return maximum


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zflag=0

        prd=1

        for i in nums:
            if i == 0:
                zflag+=1
            else:
                prd*=i
        
        res=[0]*len(nums)

        if zflag >= 2:
            return res

        for i in range(len(nums)):
            if zflag == 1 and nums[i]==0:
                res[i]=prd
            elif (zflag == 1) and (nums[i]!=0):
                res[i]=0
            else:
                res[i]=int(prd/nums[i])
        
        return res
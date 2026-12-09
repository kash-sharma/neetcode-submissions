class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res=[0]*2
        m={}
        for i in range(len(nums)):
            if (target-nums[i]) in m:
                res[0]=m[target-nums[i]]
                res[1]=i
                return res
            else:
                m[nums[i]]=i

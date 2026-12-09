class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res=[]
        m={}
        for i in range(len(nums)):
            if (target-nums[i]) in m:
                res.append(m[target-nums[i]])
                res.append(i)
                return res
            else:
                m[nums[i]]=i

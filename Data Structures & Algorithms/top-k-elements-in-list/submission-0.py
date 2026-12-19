class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm={}
        for i in nums:
            if i in hm:
                hm[i]+=1
            else:
                hm[i]=1
        
        shm=dict(sorted(hm.items(), key=lambda item: item[1], reverse=True))
        res=[]
        
        i=0
        for a,v in shm.items():
            res.append(a)
            i+=1
            if i>=k:
                return res

        
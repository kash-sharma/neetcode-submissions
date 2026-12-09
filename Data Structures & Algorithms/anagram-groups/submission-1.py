class Solution:
    def checkAnagram(str1):
        
        
        return fre

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        HashMap=defaultdict(list)
        for i in strs:
            fre=[0]*26
            for j in i:
                fre[ord(j)-ord('a')]+=1
            if tuple(fre) in HashMap:
                HashMap[tuple(fre)].append(i)
            else:
                HashMap[tuple(fre)]=[i]
                
        
        res=[]
        for i in HashMap:
            res.append(HashMap[i])
        
        return res

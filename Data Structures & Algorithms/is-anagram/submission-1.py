class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        fr=[0]*26

        for i in s:
            fr[ord(i)-ord('a')]+=1
        
        for i in t:
            fr[ord(i)-ord('a')]-=1
        
        for i in fr:
            if i!=0:
                return False
        
        return True
        
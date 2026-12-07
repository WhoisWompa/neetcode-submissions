class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        for i in s:
            seen[i] = seen.get(i,0) + 1
        
        for j in t:
            if j not in seen:
                return False
            
            seen[j]-=1
            if seen[j]==0:
                del seen[j]
        
        if len(seen)!=0:
            return False
        return True
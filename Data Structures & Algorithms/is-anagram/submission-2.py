class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        for i in s:
            letters[i] = letters.get(i,0)+1
        
        for j in t:
            if j not in letters:
                return False
                
            elif letters[j]==1:
                del letters[j]

            elif letters[j]>1:
                letters[j]-=1  

        if len(letters):
            return False

        return True

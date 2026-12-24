class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            x = str(len(s))+"#"+s
            res+=x
        return res
        
    def decode(self, s: str) -> List[str]:
        s.split()
        ans = []
        pos = 0
        while pos<len(s):
            ss_length = ""
            while s[pos]!="#":
                ss_length+=s[pos]
                pos+=1
                if pos>=len(s):
                    break
            
            start=pos+1
            end = start+int(ss_length)
            string = s[start:end]
            ans.append(string)
            pos = end
        
        return ans

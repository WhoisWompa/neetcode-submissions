class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs: 
            es = str(len(s))+"#"+s
            encoded_string = encoded_string + es
        return encoded_string
    def decode(self, s: str) -> List[str]:
        s.split()
        decoded_strs = []
        pos = 0
        while pos<len(s):
            ss_length = ""
            while s[pos]!="#":
                ss_length+=s[pos]
                pos+=1
                if pos>=len(s):
                    break
            start = pos+1
            end = start + int(ss_length)
            string = s[start:end]
            decoded_strs.append(string)
            pos = end
        return decoded_strs
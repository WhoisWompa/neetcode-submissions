class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==0:
            return 0
        repeated = {}
        max_length = 0
        start=0
        end=1
        repeated[s[0]] = 0 #letter and its position
        while end<len(s):
            if s[end] in repeated and start<=repeated[s[end]]:
                length = end-start
                max_length = max(max_length,length)
                start = repeated[s[end]]+1
            repeated[s[end]] = end
            end+=1
        max_length = max(max_length,end-start)
        return max_length
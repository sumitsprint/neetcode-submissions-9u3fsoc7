class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        see = set()

        left = 0
        l = 0
        for right in range(len(s)):
            while s[right] in see:
                see.remove(s[left])
                left += 1

            l = max(l, (right - left + 1))
            see.add(s[right]) 
            
        return l     



        


        
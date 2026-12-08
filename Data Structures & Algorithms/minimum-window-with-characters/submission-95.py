class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        win = {}
        need = {}

        min_l = float('inf')
        for n in t:
            need[n] = need.get(n, 0) + 1

        left = 0
        req = len(need)
        formed = 0
        for right in range(len(s)):
            c = s[right]
            win[c] = win.get(c, 0) + 1

            if c in need and need[c] == win[c]:
                formed += 1

            while formed == req:
                win_l = right - left + 1
                if win_l < min_l:
                    start = left
                    min_l = win_l

                win[s[left]] -= 1

                if s[left] in need and win[s[left]] < need[s[left]]:
                    formed -= 1
                    

                left += 1    
        if min_l == float('inf'):
            return "" 
        return s[start:start+min_l]      
              






            
                
            
            

                    
        
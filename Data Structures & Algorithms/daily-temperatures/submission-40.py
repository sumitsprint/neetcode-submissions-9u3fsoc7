class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        st = []
        a = [0] * len(temp)
        for i in range(len(temp)):
            while st and temp[st[-1]] < temp[i]:
                a[st[-1]] = i - st[-1]
                st.pop()
            st.append(i)
        return a  
        
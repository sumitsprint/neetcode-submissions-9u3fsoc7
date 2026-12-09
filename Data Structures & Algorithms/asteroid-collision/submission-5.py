class Solution:
    def asteroidCollision(self, a: List[int]) -> List[int]:
        st = []

        for i in range(len(a)):
            al = True
            while st and a[i] < 0 and st[-1] > 0:
                
                    
                    
                if abs(a[i]) > st[-1]:
                    st.pop()

                    
                elif abs(a[i]) == st[-1]:
                    st.pop() 
                    al = False 
                    break 
                else:
                    al = False 
                    break 
                       
                    
                    

            if al:
                st.append(a[i])
        return st

            
        

        
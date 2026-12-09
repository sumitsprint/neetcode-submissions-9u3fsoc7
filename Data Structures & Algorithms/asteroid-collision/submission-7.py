class Solution:
    def asteroidCollision(self, a: List[int]) -> List[int]:
        st = []

        for asteroid in a:
            alive = True

            while st and asteroid < 0 and st[-1] > 0:
                if abs(asteroid) > st[-1]:
                    st.pop()

                elif abs(asteroid) == st[-1]:
                    st.pop()
                    alive = False
                    break

                else:
                    alive = False
                    break

            if alive:
                st.append(asteroid)

        return st
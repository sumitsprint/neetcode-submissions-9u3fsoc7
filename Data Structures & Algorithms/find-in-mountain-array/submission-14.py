class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        left =  0
        right = mountainArr.length() - 1

        while left < right:
            mid = (left + right) // 2

            

            if mountainArr.get(mid) > mountainArr.get(mid + 1):
                right = mid 

            else:
                left = mid + 1

            l = 0
            r = left

        while l <= r:
            mid = (l + r) // 2
            if mountainArr.get(mid) == target:
                return mid

            if mountainArr.get(mid) > target:
                r = mid - 1 

            else:
                l = mid + 1

        le = left  
        ri = mountainArr.length() - 1 
        while le <= ri:
            mid = (le + ri) // 2
            if mountainArr.get(mid) == target:
                return mid

            if mountainArr.get(mid) > target:
                le = mid + 1 
                    

            else:
                ri = mid - 1
        return -1        
                    




        
                





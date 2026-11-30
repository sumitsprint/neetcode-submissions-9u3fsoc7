class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return nums

        mid = len(nums) // 2

        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        return self.merge(left, right)


    def merge(self, left, right):

        i = 0
        j = 0
        r = []

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                r.append(left[i])
                i += 1

            else:
                r.append(right[j])
                j+= 1    

        r.extend(left[i:])
        r.extend(right[j:])

        return r            
            
            




        

        


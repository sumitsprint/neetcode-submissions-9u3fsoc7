class Solution:
    def merge(self, nums1: List[int], n: int, nums2: List[int], m: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # n = len(nums1) 
        # m = len(nums2) 

        total = n + m

        w = (n + m) - 1
        p1 = n -1
        p2 = m - 1

        while p1 > -1 and p2 > -1:
            if nums1[p1] > nums2[p2]:
                nums1[w] = nums1[p1]
                p1 = p1 -1
                w = w - 1
            else:
                nums1[w] = nums2[p2]
                p2 = p2 -1
                w = w - 1

        while p2 > -1:
            nums1[w] = nums2[p2]
            p2 = p2 -1
            w = w - 1


        # return nums1        

        
        

        

        



        
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        

        left = 0
        min_s = float('inf')
        s = 0

        for right in range(len(nums)):
            s += nums[right]

            while s >= target:
                min_s = min(min_s, right - left + 1)
                s -= nums[left]
                left += 1
        if min_s == float('inf'):
            return 0        

                

        return min_s        




        
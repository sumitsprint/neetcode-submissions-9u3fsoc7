class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_a = 0
        left = 0
        n = len(height)
        right = n - 1

        while left < right:
            if height[left] < height[right]:
                ht = height[left]
                w = right - left
                max_a = max(max_a, (w * ht))
                left += 1
            else:
                ht = height[right]
                w = right - left
                max_a = max(max_a, (w * ht))
                right -= 1
        return max_a        






        
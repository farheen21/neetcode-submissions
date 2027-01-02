 
# # heights = [1,7,2,5,4,7,3,6]

# left = 1
# right = 1

# max_area = 36 

# 7 * 4 


class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            area = (right - left) * min(heights[left] , heights[right])

            max_area = max(area , max_area)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_area


        

        
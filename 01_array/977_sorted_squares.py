"""
题目：977.有序数组的平方
链接：https://leetcode.cn/problems/squares-of-a-sorted-array/

知识点：数组、双指针
难度：简单

解题思路：
1.左右双指针
2.从后往前填充结果数组

时间复杂度：O(n)
空间复杂度：O(n)
"""

# class Solution:

#     def sortedSquares(self, nums: list[int]) -> list[int]:
#         left = 0
#         right = len(nums) - 1
#         result = []
#         while left <= right:
#             if abs(nums[left]) > abs(nums[right]):
#                 result.append(nums[left] ** 2)
#                 left += 1
#             else:
#                 result.append(nums[right] ** 2)
#                 right -= 1
#         result.reverse()
#         return result


class Solution:

    def sortedSquares(self, nums: list[int]) -> list[int]:
        left = 0
        right = len(nums) - 1
        result = [0] * len(nums)
        index = len(nums) - 1
        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result[index] = nums[left] ** 2
                left += 1
            else:
                result[index] = nums[right] ** 2
                right -= 1
            index -= 1
        return result


if __name__ == "__main__":

    solution = Solution()
    nums = [-4, -1, 0, 3, 10]
    result = solution.sortedSquares(nums)
    print(result)

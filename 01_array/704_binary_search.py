"""
题目：704. 二分查找
链接：https://leetcode.cn/problems/binary-search/

知识点：数组、二分查找
难度：简单

时间复杂度：O(log n)
空间复杂度：O(1)

解题思路：
使用左闭右闭区间 [left, right]。
每次比较中间元素与目标值，缩小搜索范围。
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1


if __name__ == "__main__":
    solution = Solution()

    nums = [-1, 0, 3, 5, 9, 12]
    target = 9

    print(solution.search(nums, target))

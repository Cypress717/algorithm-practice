"""
题目：27. 移除元素
链接：https://leetcode.cn/problems/remove-element/

知识点：数组、双指针
难度：简单

解题思路：
1.
2.
3.

时间复杂度：
空间复杂度：

易错点：
1.
"""


class Solution:

    def removeElement(self, nums: list[int], val: int) -> int:
        # 快慢指针
        fast = 0
        slow = 0
        while fast < len(nums):
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
            fast += 1
        return slow


if __name__ == "__main__":

    solution = Solution()

    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2

    result = solution.removeElement(nums, val)

    print("移除后的长度：", result)
    print("移除后的数组：", nums[:result])
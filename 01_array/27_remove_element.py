"""
题目：27. 移除元素
链接：https://leetcode.cn/problems/remove-element/

知识点：数组、快慢指针
难度：简单

解题思路：
使用快慢指针。
fast 遍历数组，寻找不等于 val 的元素；
slow 指向有效元素的存放位置。
当 fast 找到有效元素时，将其覆盖到 nums[slow]，
然后 slow 向后移动。

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:

    def removeElement(self, nums: list[int], val: int) -> int:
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

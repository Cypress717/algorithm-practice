"""
题目：207.长度最小的子数组
链接：https://leetcode.cn/problems/minimum-size-subarray-sum/

知识点：数组、滑动窗口
难度：中等

解题思路：
1.使用滑动窗口的方式，定义两个指针left和right，分别表示当前窗口的左右边界。
2.右指针不断向右移动，扩大窗口，直到窗口内的元素和大于等于目标值。
3.当窗口内的元素和大于等于目标值时，先更新最小长度，然后左指针向右移动，缩小窗口，直到窗口内的元素和小于目标值。
4.重复步骤2和3，直到右指针到达数组末尾。
5.如果找到了符合条件的子数组，返回最小长度，否则返回0。

时间复杂度：O(n)
空间复杂度：O(1)
"""


class Solution:

    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        right = 0
        total = 0
        min_len = len(nums) + 1

        while right < len(nums):
            total += nums[right]

            while total >= target:
                min_len = min(min_len, right - left + 1)
                total -= nums[left]
                left += 1

            right += 1

        if min_len != len(nums) + 1:
            return min_len
        else:
            return 0


if __name__ == "__main__":

    solution = Solution()

    target = 7
    nums = [2, 3, 1, 2, 4, 3]
    result = solution.minSubArrayLen(target, nums)
    print(result)

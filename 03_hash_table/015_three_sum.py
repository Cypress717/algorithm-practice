"""
题目：15.三数之和
链接：https://leetcode.cn/problems/3sum/

知识点：哈希表、双指针、排序
难度：中等

解题思路：
1. 对数组进行排序
2. 遍历数组，固定第一个数字，固定数字去重
3. 初始化左右指针
4. 使用 while 循环寻找另外两个数字
5. 根据总和移动指针
6. 如果总和为 0，保存结果并处理重复元素

时间复杂度：O(n^2)
空间复杂度：O(1)
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # 1. 对数组进行排序
        nums.sort()

        # 2. 创建结果列表
        result = []

        # 3. 遍历数组，固定第一个数字
        for i in range(len(nums) - 2):

            # 4. 固定数字去重
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 5. 初始化左右指针
            left, right = i + 1, len(nums) - 1

            # 6. 使用 while 循环寻找另外两个数字
            while left < right:

                # 7. 计算三个数字之和
                total = nums[i] + nums[left] + nums[right]

                # 8. 根据总和移动指针
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    # 9. 如果总和为 0，保存结果并处理重复元素
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result


if __name__ == "__main__":

    solution = Solution()

    # 测试用例
    result = solution.threeSum([-1, 0, 1, 2, -1, -4])
    print(result)

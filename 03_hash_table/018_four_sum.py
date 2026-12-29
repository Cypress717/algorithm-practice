"""
题目：18.四数之和
链接：https://leetcode.cn/problems/4sum/

知识点：散列表、双指针、排序
难度：中等

解题思路：
1. 对数组排序
2. 创建结果列表
3. 第一层循环，固定第一个数字，第一次剪枝
4. 固定第一个数字去重
5. 第二层循环，固定第二个数字，第二次剪枝
6. 固定第二个数字去重
7. 初始化左右指针
8. 使用 while 循环寻找剩余两个数字
9. 计算四个数字之和
10. 根据总和移动指针
11. 找到答案后保存并处理重复元素

时间复杂度：O(n^3)
空间复杂度：O(n)
"""


class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        # 1. 对数组排序
        nums.sort()

        # 2. 创建结果列表
        result = []

        # 3. 第一层循环，固定第一个数字
        for i in range(len(nums) - 3):

            # 第一层剪枝
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break

            if nums[i] + nums[-1] + nums[-2] + nums[-3] < target:
                continue

            # 4. 固定第一个数字去重
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 5. 第二层循环，固定第二个数字
            for j in range(i + 1, len(nums) - 2):

                # 第二层剪枝
                if nums[i] + nums[j] + nums[j + 1] + nums[j + 2] > target:
                    break

                if nums[i] + nums[j] + nums[-1] + nums[-2] < target:
                    continue

                # 6. 固定第二个数字去重
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # 7. 初始化左右指针
                left, right = j + 1, len(nums) - 1

                # 8. 使用 while 循环寻找剩余两个数字
                while left < right:

                    # 9. 计算四个数字之和
                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    # 10. 根据总和移动指针
                    if total < target:
                        left += 1

                    elif total > target:
                        right -= 1

                    else:
                        # 11. 找到答案后保存并处理重复元素
                        result.append([nums[i], nums[j], nums[left], nums[right]])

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
    result = solution.fourSum([1, 0, -1, 0, -2, 2], 0)
    print(result)

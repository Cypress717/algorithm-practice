"""
题目：1.两数之和
链接：https://leetcode.cn/problems/two-sum/

知识点：哈希表、数组
难度：简单

解题思路：
1. 创建字典，保存数字及其下标
2. 遍历数组，获取当前数字
3. 计算需要寻找的补数
4. 判断补数是否存在于字典
5. 如果不存在，将当前数字及下标存入字典

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # 1. 创建字典，保存数字及其下标
        num_dict = {}

        # 2. 遍历数组，获取当前数字
        for i, num in enumerate(nums):

            # 3. 计算需要寻找的补数
            complement = target - num

            # 4. 判断补数是否存在于字典
            if complement in num_dict:
                return [num_dict[complement], i]

            # 5. 如果不存在，将当前数字及下标存入字典
            num_dict[num] = i
            # print(num_dict)


if __name__ == "__main__":

    solution = Solution()
    nums = [2, 7, 11, 15]
    target = 9

    # 测试用例
    result = solution.twoSum(nums, target)
    print(result)  # [0, 1]

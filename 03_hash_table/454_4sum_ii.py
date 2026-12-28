"""
题目：454.四数相加 II
链接：https://leetcode.cn/problems/4sum-ii/

知识点：哈希表、分组统计
难度：中等

解题思路：四个数组分成两组
1. 遍历 nums1 和 nums2，统计所有两数之和出现的次数。
2. 遍历 nums3 和 nums4，计算两数之和的相反数。
3. 在字典中查找这个相反数。
4. 将对应的出现次数累加到结果中。


时间复杂度：O(n^2)
空间复杂度：O(n^2)
"""


class Solution:
    def fourSumCount(
        self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]
    ) -> int:

        # 1. 创建字典，统计 nums1 和 nums2 的两数之和
        dic = {}

        # 2. 遍历 nums1 和 nums2，统计出现次数
        for i in nums1:
            for j in nums2:
                dic[i + j] = dic.get(i + j, 0) + 1
                # if i + j in dic:
                #     dic[i + j] += 1
                # else:
                #     dic[i + j] = 1

        # 3. 遍历 nums3 和 nums4
        count = 0
        for i in nums3:
            for j in nums4:

                # 4. 计算需要寻找的相反数
                target = -(i + j)

                # 5. 查询字典，将出现次数累加到结果
                if target in dic:
                    count += dic[target]

        return count


if __name__ == "__main__":

    solution = Solution()
    num1 = [1, 2]
    num2 = [-2, -1]
    num3 = [-1, 2]
    num4 = [0, 2]

    # 测试用例
    result = solution.fourSumCount(num1, num2, num3, num4)
    print(result)

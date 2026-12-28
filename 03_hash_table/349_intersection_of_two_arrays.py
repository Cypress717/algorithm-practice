"""
题目：349.两个数组的交集
链接：https://leetcode.cn/problems/intersection-of-two-arrays/

知识点：哈希表、集合Set
难度：简单

解题思路：
1.将 nums1 转换为集合
2.创建结果集合
3.遍历 nums2，判断元素是否存在
4.将结果集合转换为列表

时间复杂度：O(m+n)
空间复杂度：O(m+n)
"""


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:

        # 1. 将 nums1 转换为集合
        set1 = set(nums1)

        # 2. 创建结果集合
        result_set = set()

        # 3. 遍历 nums2，判断元素是否存在
        for num in nums2:
            if num in set1:
                result_set.add(num)

        # 4. 将结果集合转换为列表
        return list(result_set)

        # return list(set(nums1) & set(nums2))


if __name__ == "__main__":

    solution = Solution()
    nums1 = [1, 2, 2, 1]
    nums2 = [2, 2]

    # 测试用例
    result = solution.intersection(nums1, nums2)
    print(result)

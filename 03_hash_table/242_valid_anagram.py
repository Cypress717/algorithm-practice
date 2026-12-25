"""
题目：242.有效的字母异位词
链接：https://leetcode.cn/problems/valid-anagram/

知识点：哈希表、数组、字典
难度：简单

解题思路：
1. 创建字典，统计 s 中每个字符出现的次数
2. 遍历 t，减少对应字符计数
3. 判断字典中所有字符计数是否为 0

时间复杂度：O(n)
空间复杂度：O(n)
"""


class Solution:
    """方法一：字典"""

    # def isAnagram(self, s: str, t: str) -> bool:

    #     # 1. 判断两个字符串长度是否相同
    #     if len(s) != len(t):
    #         return False

    #     # 2. 创建字典
    #     dic = {}

    #     # 3. 遍历 s，统计字符出现次数
    #     # dic[i] = dic.get(i, 0) + 1
    #     for i in s:
    #         if i not in dic:
    #             dic[i] = 1
    #         else:
    #             dic[i] += 1

    #     # 4. 遍历 t，减少对应字符计数
    #     for i in t:
    #         if i not in dic:
    #             return False
    #         else:
    #             dic[i] -= 1

    #     # 5. 判断是否满足条件
    #     for i in dic.values():
    #         if i != 0:
    #             return False

    #     return True

    #     # for i in t:
    #     #     if i not in dic:
    #     #         return False
    #     #     dic[i] -= 1
    #     #     if dic[i] < 0:
    #     #         return False

    #     # return True

    """ 方法二：数组 """

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26

        # 统计 s 中的字符
        for i in s:
            count[ord(i) - ord("a")] += 1

        # 扣减 t 中的字符
        for i in t:
            index = ord(i) - ord("a")
            count[index] -= 1

            if count[index] < 0:
                return False

        return True


if __name__ == "__main__":

    solution = Solution()

    # 测试用例
    result = solution.isAnagram("anagram", "nagaram")
    print(result)

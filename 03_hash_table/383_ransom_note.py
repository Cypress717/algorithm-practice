"""
题目：383.赎金信
链接：https://leetcode.cn/problems/ransom-note/

知识点：哈希表、字符串、数组
难度：简单

解题思路：
1. 创建长度为 26 的数组，用于统计 magazine 中字符出现次数
2. 遍历 magazine，统计字符出现次数
3. 遍历 ransomNote，扣减对应字符
4. 判断字符数量是否足够

时间复杂度：O(m + n)
空间复杂度：O(1)
"""


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        # 1. 创建长度为 26 的数组
        magazine_dict = [0] * 26

        # 2. 统计 magazine 中字符出现次数
        for c in magazine:
            magazine_dict[ord(c) - ord("a")] += 1

        # 3. 遍历 ransomNote，扣减对应字符
        for c in ransomNote:
            magazine_dict[ord(c) - ord("a")] -= 1

            # 4. 判断字符数量是否足够
            if magazine_dict[ord(c) - ord("a")] < 0:
                return False

        return True


if __name__ == "__main__":

    solution = Solution()
    result = solution.canConstruct("a", "b")
    print(result)

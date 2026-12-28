"""
题目：202.快乐数
链接：https://leetcode.cn/problems/happy-number/

知识点：哈希表、循环检测
难度：简单

解题思路：
1. 创建集合，记录出现过的数字
2. 判断是否得到 1 或进入循环
3. 记录当前数字
4. 计算下一个数字

时间复杂度：O(k*d)
空间复杂度：O(k)
"""


def get_next(n):
    total = 0

    while n:
        digit = n % 10
        total += digit**2
        n //= 10

    return total


class Solution:
    def isHappy(self, n: int) -> bool:

        # 1. 创建集合，记录出现过的数字
        seen = set()

        # 2. 判断是否得到 1 或进入循环
        while n != 1 and n not in seen:

            # 3. 记录当前数字
            seen.add(n)

            # 4. 计算下一个数字
            n = get_next(n)

        return n == 1


if __name__ == "__main__":

    solution = Solution()

    # 测试用例
    result = solution.isHappy(19)
    print(result)

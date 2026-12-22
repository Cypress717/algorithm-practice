"""
题目：59.螺旋矩阵Ⅱ
链接：https://leetcode.cn/problems/spiral-matrix-ii/

知识点：数组、模拟
难度：中等

解题思路：
1.使用四个指针分别表示当前矩阵的上下左右边界，初始值为0、n-1、0、n-1。
2.按照顺时针方向填充矩阵，每次填充一行或一列后，相应地移动边界指针。
3.重复步骤2直到所有位置都被填充。
4.返回填充好的矩阵。

时间复杂度：O(n^2)
空间复杂度：O(n^2)
"""


class Solution:

    def generateMatrix(self, n: int) -> list[list[int]]:
        matrix = [[0] * n for _ in range(n)]
        left, right, top, bottom = 0, n - 1, 0, n - 1
        num = 1

        while left <= right and top <= bottom:
            for i in range(left, right + 1):
                matrix[top][i] = num
                num += 1
            top += 1
            for i in range(top, bottom + 1):
                matrix[i][right] = num
                num += 1
            right -= 1
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    matrix[bottom][i] = num
                    num += 1
                bottom -= 1
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    matrix[i][left] = num
                    num += 1
                left += 1

        return matrix


if __name__ == "__main__":

    solution = Solution()
    result = solution.generateMatrix(5)
    print(result)

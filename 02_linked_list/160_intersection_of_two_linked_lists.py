"""
题目：160.相交链表
链接：https://leetcode.cn/problems/intersection-of-two-linked-lists/

知识点：链表
难度：简单

解题思路：
使用双指针法，分别遍历两个链表，当一个指针到达链表末尾时，将其指向另一个链表的头节点。
这样两个指针最终会在相交节点相遇，或者同时到达链表末尾（即没有相交节点）。

收获：
1.通过切换遍历起点，消除两个链表的长度差异。
2.链表相交判断的是节点身份，而不是节点数值。

时间复杂度：O(m+n)，其中 m 和 n 分别是两个链表的长度。
空间复杂度：O(1)
"""

from unittest import result


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode | None:
        pA = headA
        pB = headB

        while pA is not pB:
            # 更新 pA
            pA = headB if pA is None else pA.next

            # 更新 pB
            pB = headA if pB is None else pB.next

        return pA


if __name__ == "__main__":

    solution = Solution()
    common = ListNode(8, ListNode(4, ListNode(5)))
    headA = ListNode(4, ListNode(1, common))
    headB = ListNode(5, ListNode(6, ListNode(1, common)))
    result = solution.getIntersectionNode(headA, headB)
    print(result.val)  # 输出相交节点的值

    # 测试用例
    # result = solution.solve()
    # print(result)

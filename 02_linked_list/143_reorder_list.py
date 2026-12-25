"""
题目：143.重排链表
链接：https://leetcode.cn/problems/reorder-list/

知识点：链表
难度：中等

解题思路：
1.使用快慢指针寻找中点
2.断开链表
3.反转后半部分
4.交替合并两个链表

时间复杂度：O(n)
空间复杂度：O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: ListNode | None) -> None:

        # 1. 使用快慢指针寻找中点
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. 断开链表
        second = slow.next
        slow.next = None

        # 3. 反转后半部分
        pre = None
        cur = second
        while cur:
            tmp = cur.next
            cur.next = pre
            pre = cur
            cur = tmp
        second = pre

        # 4. 交替合并两个链表
        first = head
        while first and second:
            tmp1 = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2


if __name__ == "__main__":

    solution = Solution()

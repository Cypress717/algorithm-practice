"""
题目：206.反转链表
链接：https://leetcode.cn/problems/reverse-linked-list/

知识点：链表、双指针
难度：简单

解题思路：
1.使用双指针法，pre指针指向前一个节点，cur指针指向当前节点。
2.在遍历链表的过程中，将当前节点的next指针指向前一个节点。
3.更新pre和cur指针，继续遍历，直到cur指针为空。
4.返回新的头节点，即pre指针。

时间复杂度：O(n)
空间复杂度：O(1)
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:

    def reverseList(self, head: ListNode | None) -> ListNode | None:
        pre = None
        cur = head
        while cur:
            tmp = cur.next
            cur.next = pre
            pre = cur
            cur = tmp
        return pre


if __name__ == "__main__":

    solution = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    result = solution.reverseList(head)
    while result:
        print(result.val, end=" -> ")
        result = result.next
    print("None")

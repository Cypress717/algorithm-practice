"""
题目：19.删除链表的倒数第 N 个结点
链接：https://leetcode.cn/problems/remove-nth-node-from-end-of-list/

知识点：链表、快慢指针
难度：中等

解题思路：
1.设置一个虚拟头节点dummy，指向链表的头节点head。
2.使用快慢指针，让快指针先走n步。
3.然后同时移动快慢指针，直到快指针到达链表末尾。此时慢指针指向要删除的节点的前一个节点。
4.删除倒数第n个节点，即将慢指针的next指针指向要删除节点的下一个节点。

时间复杂度：O(n)
空间复杂度：O(1)
"""

from email import header


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head
        fast = slow = dummy

        # 让 fast 指针先走 n 步
        for _ in range(n):
            fast = fast.next

        # 同时移动 fast 和 slow 指针
        while fast.next:
            fast = fast.next
            slow = slow.next

        # 删除倒数第 n 个节点
        slow.next = slow.next.next

        return dummy.next


if __name__ == "__main__":

    solution = Solution()
    header = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    result = solution.removeNthFromEnd(header, 2)
    while result:
        print(result.val, end=" -> ")
        result = result.next
    print("None")

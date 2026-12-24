"""
题目：24.两两交换链表中的节点
链接：https://leetcode.cn/problems/swap-nodes-in-pairs/

知识点：链表
难度：中等

解题思路：
1.设置一个虚拟头节点dummy，指向链表的头节点head。
2.使用指针cur遍历链表，每次处理两个相邻的节点。
3.交换这两个节点的位置，并更新指针。
4.继续处理下一个节点对，直到遍历完整个链表。
5.返回dummy.next作为新的头节点。

时间复杂度：O(n)
空间复杂度：O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head

        cur = dummy

        while cur.next and cur.next.next:
            first = cur.next
            second = cur.next.next
            first.next = second.next
            second.next = first
            cur.next = second
            cur = first

        return dummy.next


if __name__ == "__main__":

    solution = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    result = solution.swapPairs(head)
    while result:
        print(result.val, end=" -> ")
        result = result.next
    print("None")

"""
题目：203.移除链表元素
链接：https://leetcode.cn/problems/remove-linked-list-elements/

知识点：链表
难度：简单

解题思路：
1.构造一个虚拟头结点dummy，指向链表的头结点head，为了方便处理头结点可能被删除的情况。
2.遍历链表，如果当前节点的下一个节点的值等于val，则跳过该节点；否则，移动到下一个节点。
3.返回dummy.next。

时间复杂度：O(n)
空间复杂度：O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        """
        算法实现
        """
        dummy = ListNode(0)
        dummy.next = head
        current = dummy
        while current.next:
            if current.next.val == val:
                current.next = current.next.next
            else:
                current = current.next
        return dummy.next


if __name__ == "__main__":

    solution = Solution()
    head = ListNode(
        1, ListNode(2, ListNode(6, ListNode(3, ListNode(4, ListNode(5, ListNode(6))))))
    )
    result = solution.removeElements(head, 6)
    # 遍历输出链表
    while result:
        print(result.val, end=" -> ")
        result = result.next

    print("None")

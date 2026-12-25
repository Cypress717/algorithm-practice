"""
题目：234.回文链表
链接：https://leetcode.cn/problems/palindrome-linked-list/

知识点：链表
难度：简单

解题思路：
1. 使用快慢指针找到链表的中点
2. 反转链表的后半部分
3. 比较链表的前半部分和反转后的后半部分

时间复杂度：O(n)
空间复杂度：O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:

        # 1. 快慢指针寻找中点
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. 反转后半部分链表
        pre = None
        cur = slow
        while cur:
            tmp = cur.next
            cur.next = pre
            pre = cur
            cur = tmp

        # 3. 比较两个部分
        left, right = head, pre
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True


if __name__ == "__main__":

    solution = Solution()
    head = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))

    # 测试用例
    result = solution.isPalindrome(head)
    print(result)

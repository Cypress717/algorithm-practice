"""
题目：142.环形链表 II
链接：https://leetcode.cn/problems/linked-list-cycle-ii/

知识点：链表、快慢指针
难度：中等

解题思路：
1. 使用快慢指针判断链表是否有环，如果有环，找到相遇点。
2. 将慢指针重新指向链表头部，然后快慢指针同时移动，每次移动一步，直到两者相遇，相遇点即为环的入口。

第二阶段的证明：
定义：
- a：链表头到环入口的距离
- b：环入口到相遇点的距离
- c：相遇点到环入口的距离

第一次相遇时：
- slow走过的距离为：a + b
- fast走过的距离为：a + b + n(b + c) = 2(a + b) 整理得到：a = (n - 1)(b + c) + c
这说明：从头节点走到环入口的距离，等于从第一次相遇点继续沿环走到环入口的距离，再加上若干个完整环的长度。
所以，第二阶段中，慢指针从头节点出发，快指针从第一次相遇点出发，两者最终会在环入口相遇。

第一次相遇时，slow走过的距离一定是：a + b，而不是 a + b + n(b + c)。

时间复杂度：O(n)
空间复杂度：O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def detectCycle(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head

        # 第一阶段：寻找相遇点
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                break
        else:
            return None

        # 第二阶段：寻找环入口
        slow = head

        while slow is not fast:
            slow = slow.next
            fast = fast.next

        return slow


def create_linked_list(values, pos):
    """
    values: 节点值列表
    pos: 环入口索引，无环时为 -1
    """
    if not values:
        return None, None

    nodes = [ListNode(val) for val in values]

    # 连接普通链表
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    # 创建环
    if pos != -1:
        nodes[-1].next = nodes[pos]
        return nodes[0], nodes[pos]

    return nodes[0], None


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # 测试名称、节点值、环入口索引
        ("空链表", [], -1),
        ("单节点无环", [1], -1),
        ("单节点自环", [1], 0),
        ("头节点入环", [1, 2, 3], 0),
        ("中间节点入环", [1, 2, 3, 4, 5], 2),
        ("最后一个节点入环", [1, 2, 3, 4], 3),
        ("普通无环链表", [1, 2, 3, 4, 5], -1),
    ]

    for name, values, pos in test_cases:
        head, expected = create_linked_list(values, pos)

        result = solution.detectCycle(head)

        passed = result is expected

        print(f"{name}: {'通过' if passed else '失败'}")

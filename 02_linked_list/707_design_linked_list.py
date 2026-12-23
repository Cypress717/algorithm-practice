"""
题目：707.设计链表
链接：https://leetcode.cn/problems/design-linked-list/

知识点：链表
难度：中等

解题思路：
1.
2.
3.

int get(int index)：获取链表中第 index 个节点的值。如果索引无效，则返回 -1。
时间复杂度：O(n)
空间复杂度：O(1)

void addAtHead(int val)：在链表的第一个元素之前添加一个值为 val 的节点。插入后，新节点将成为链表的第一个节点。
时间复杂度：O(1)
空间复杂度：O(1)

void addAtTail(int val)：将值为 val 的节点追加到链表的最后一个元素。
时间复杂度：O(n)
空间复杂度：O(1)

void addAtIndex(int index, int val)：在链表中的第 index 个节点之前添加值为 val 的节点。如果 index 等于链表的长度，则该节点将附加到链表的末尾。如果 index 大于链表长度，则不会插入节点。
时间复杂度：O(n)
空间复杂度：O(1)

void deleteAtIndex(int index)：如果索引 index 有效，则删除链表中的第 index 个节点。
时间复杂度：O(n)
空间复杂度：O(1)
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class MyLinkedList:

    def __init__(self):
        self.dummy = ListNode(0)  # 虚拟头结点
        self.size = 0  # 链表长度

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        current = self.dummy.next
        for _ in range(index):
            current = current.next
        return current.val

    def addAtHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.dummy.next
        self.dummy.next = new_node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        new_node = ListNode(val)
        current = self.dummy
        while current.next:
            current = current.next
        current.next = new_node
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        index = max(index, 0)
        if index > self.size:
            return
        new_node = ListNode(val)
        current = self.dummy
        for _ in range(index):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        index = max(index, 0)
        if index >= self.size:
            return
        current = self.dummy
        for _ in range(index):
            current = current.next
        current.next = current.next.next
        self.size -= 1


if __name__ == "__main__":
    linked_list = MyLinkedList()

    linked_list.addAtHead(1)
    linked_list.addAtTail(3)
    linked_list.addAtIndex(1, 2)

    print(linked_list.get(1))  # 2

    linked_list.deleteAtIndex(1)

    print(linked_list.get(1))  # 3
    print(linked_list.get(3))  # -1

    linked_list.addAtIndex(-1, 5)
    print(linked_list.get(0))  # 5

    print(linked_list.size)  # 3

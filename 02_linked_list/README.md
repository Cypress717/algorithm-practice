# 02 链表（Linked List）

## 一、学习内容

- [x] 链表节点与指针引用
- [x] 虚拟头节点（Dummy Head）
- [x] 链表的查询、插入与删除
- [x] 双指针
- [x] 链表反转与头插法

## 二、刷题记录

| 题号 | 题目名称 | 难度 | 核心知识点 | 状态 |
|---|---|---|---|---|
| [203](https://leetcode.cn/problems/remove-linked-list-elements/) | 移除链表元素 | 简单 | 虚拟头节点、删除节点 | 已完成 |
| [707](https://leetcode.cn/problems/design-linked-list/) | 设计链表 | 中等 | 链表设计、查询、插入、删除、长度维护 | 已完成 |
| [206](https://leetcode.cn/problems/reverse-linked-list/) | 反转链表 | 简单 | 双指针、头插法、指针反转 | 已完成 |

## 三、重点知识总结

### 1. 链表节点与引用

单链表节点通常包含两个部分：

- val：节点存储的数据。
- next：指向下一个节点的引用；最后一个节点的 next 为 None。

链表节点不要求在内存中连续存储，访问指定位置通常需要从头节点开始逐个遍历。

### 2. 虚拟头节点（Dummy Head）

虚拟头节点是一个辅助节点，不属于题目要求的实际数据节点。

    dummy = ListNode(0)
    dummy.next = head

它为原链表头节点提供一个统一的前驱节点，可以简化头节点的插入和删除操作。操作完成后，通常返回 dummy.next。

### 3. 删除链表元素：LeetCode 203

使用虚拟头节点和一个遍历指针：

- 从 dummy 开始，检查 current.next。
- 如果下一个节点的值等于目标值，就执行 current.next = current.next.next。
- 删除后不移动 current，继续检查新的 current.next，避免遗漏连续的目标节点。
- 如果下一个节点不需要删除，再将 current 向后移动。

复杂度：时间 O(n)，额外空间 O(1)。

### 4. 设计链表：LeetCode 707

使用虚拟头节点和 self.size 管理链表：

- get(index)：索引必须满足 0 <= index < size，从 dummy.next 开始遍历。
- addAtHead(val)：将新节点插入虚拟头节点之后，时间 O(1)。
- addAtTail(val)：遍历到尾节点后插入，当前实现时间 O(n)。
- addAtIndex(index, val)：负数索引按 0 处理；大于 size 时不插入；等于 size 时允许尾部插入。
- deleteAtIndex(index)：负数索引按 0 处理；索引大于或等于 size 时不删除。

插入节点时，先连接新节点与原后继节点，再修改前驱节点的 next，避免断开原链表。

查询、指定位置插入和删除均需要遍历，时间复杂度为 O(n)；头部插入为 O(1)。这些操作的额外空间复杂度均为 O(1)。

### 5. 反转链表：LeetCode 206

#### 方法一：双指针迭代法

使用 pre、cur 和临时指针 tmp：

    pre = None
    cur = head

    while cur:
        tmp = cur.next
        cur.next = pre
        pre = cur
        cur = tmp

    return pre

关键步骤：

1. 保存当前节点的后继节点，防止修改指针后丢失剩余链表。
2. 将当前节点指向前一个节点。
3. 更新前驱指针和当前指针。
4. 循环结束后，pre 就是反转后的新头节点。

#### 方法二：头插法

不使用虚拟头节点时，可以用 new_head 表示已经反转部分的头节点：

    new_head = None
    current = head

    while current:
        temp = current.next
        current.next = new_head
        new_head = current
        current = temp

    return new_head

每次从原链表取出一个节点，将其插入已处理链表的头部。两种方法本质上都是修改节点的 next 指向，均为原地反转。

复杂度：时间 O(n)，额外空间 O(1)。

## 四、易错点

- 虚拟头节点不是实际数据节点，访问第一个真实节点应使用 dummy.next。
- 删除节点时检查 current.next，删除后不要立即移动 current。
- 链表插入时先设置 new_node.next，再设置前驱节点的 next。
- 707 题中，查询索引要求 index < size；插入允许 index == size。
- 每次成功插入或删除后，都要同步更新 self.size。
- 反转链表时必须先保存 cur.next，再修改当前节点的指向。
- 空链表、单节点链表、连续目标节点和头尾边界都应纳入测试。
- 节点引用可能为 None，访问 next 或 val 前应确保节点非空。自引用类型注解可使用 from __future__ import annotations。

## 五、复习记录

| 日期 | 题目/知识点 | 复习情况 |
|---|---|---|
| 2026-12-23 | 203. 移除链表元素 | 已完成 |
| 2026-12-23 | 707. 设计链表 | 已完成 |
| 2026-12-23 | 206. 反转链表（双指针与头插法） | 已完成 |

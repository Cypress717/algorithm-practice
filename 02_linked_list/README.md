# 02 链表（Linked List）

## 一、学习内容

- [x] 链表节点与指针引用
- [x] 虚拟头节点（Dummy Head）
- [x] 链表的查询、插入与删除
- [x] 双指针与快慢指针
- [x] 链表反转与头插法
- [x] 链表相交与环形链表
- [x] 链表中点、后半部分反转与交替合并

## 二、刷题记录

| 题号 | 题目名称 | 难度 | 核心知识点 | 状态 |
|---|---|---|---|---|
| [203](https://leetcode.cn/problems/remove-linked-list-elements/) | 移除链表元素 | 简单 | 虚拟头节点、删除节点 | 已完成 |
| [707](https://leetcode.cn/problems/design-linked-list/) | 设计链表 | 中等 | 链表设计、查询、插入、删除、长度维护 | 已完成 |
| [206](https://leetcode.cn/problems/reverse-linked-list/) | 反转链表 | 简单 | 双指针、头插法、指针反转 | 已完成 |
| [24](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 两两交换链表中的节点 | 中等 | 虚拟头节点、多指针、局部指针调整 | 已完成 |
| [19](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | 删除链表的倒数第 N 个结点 | 中等 | 快慢指针、虚拟头节点 | 已完成 |
| [160](https://leetcode.cn/problems/intersection-of-two-linked-lists/) | 相交链表 | 简单 | 双指针切换、节点身份判断 | 已完成 |
| [142](https://leetcode.cn/problems/linked-list-cycle-ii/) | 环形链表 II | 中等 | Floyd 判圈算法、快慢指针、数学推导 | 已完成 |
| [234](https://leetcode.cn/problems/palindrome-linked-list/) | 回文链表 | 简单 | 快慢指针、反转后半部分、链表比较 | 已完成（补充练习） |
| [143](https://leetcode.cn/problems/reorder-list/) | 重排链表 | 中等 | 寻找中点、断链、反转、交替合并 | 已完成 |

## 三、重点知识总结

### 1. 链表节点与引用

单链表节点通常包含两个部分：

- `val`：节点存储的数据。
- `next`：指向下一个节点的引用；最后一个节点的 `next` 为 `None`。

链表节点不要求在内存中连续存储，访问指定位置通常需要从头节点开始逐个遍历。

判断两个节点是否为同一个节点，应比较对象身份，例如 `nodeA is nodeB`，不能只比较 `val`。

### 2. 虚拟头节点（Dummy Head）

虚拟头节点是一个辅助节点，不属于题目要求的实际数据节点。

    dummy = ListNode(0)
    dummy.next = head

它为原链表头节点提供统一的前驱节点，可以简化头节点的插入、删除和局部交换操作。操作完成后，通常返回 `dummy.next`。

### 3. 删除链表元素：LeetCode 203

使用虚拟头节点和一个遍历指针：

- 从 `dummy` 开始，检查 `current.next`。
- 如果下一个节点的值等于目标值，就执行 `current.next = current.next.next`。
- 删除后不移动 `current`，继续检查新的 `current.next`，避免遗漏连续的目标节点。
- 如果下一个节点不需要删除，再将 `current` 向后移动。

复杂度：时间 O(n)，额外空间 O(1)。

### 4. 设计链表：LeetCode 707

使用虚拟头节点和 `self.size` 管理链表：

- `get(index)`：索引必须满足 `0 <= index < size`，从 `dummy.next` 开始遍历。
- `addAtHead(val)`：将新节点插入虚拟头节点之后，时间 O(1)。
- `addAtTail(val)`：遍历到尾节点后插入，当前实现时间 O(n)。
- `addAtIndex(index, val)`：负数索引按 0 处理；大于 `size` 时不插入；等于 `size` 时允许尾部插入。
- `deleteAtIndex(index)`：负数索引按 0 处理；索引大于或等于 `size` 时不删除。

插入节点时，先连接新节点与原后继节点，再修改前驱节点的 `next`，避免断开原链表。每次成功插入或删除后，都要同步更新 `self.size`。

### 5. 反转链表：LeetCode 206

#### 方法一：双指针迭代法

    pre = None
    cur = head

    while cur:
        tmp = cur.next
        cur.next = pre
        pre = cur
        cur = tmp

    return pre

先保存当前节点的后继节点，再反转当前节点指向，最后更新前驱和当前指针。

#### 方法二：头插法（不使用虚拟头节点）

    new_head = None
    current = head

    while current:
        temp = current.next
        current.next = new_head
        new_head = current
        current = temp

    return new_head

每次从原链表取出一个节点，将其插入已处理链表的头部。两种方法本质上都是修改节点的 `next` 指向，均为原地反转。

复杂度：时间 O(n)，额外空间 O(1)。

### 6. 两两交换链表节点：LeetCode 24

使用虚拟头节点，维护当前交换区域的前驱节点 `cur`，以及待交换的 `first`、`second`：

    first = cur.next
    second = cur.next.next

    first.next = second.next
    second.next = first
    cur.next = second

    cur = first

交换完成后，原来的 `first` 成为这一组的第二个节点，同时也是下一组交换的前驱节点。

循环条件应确保至少还有两个节点，例如 `while cur.next and cur.next.next`。如果剩余节点数为奇数，最后一个节点保持不变。

复杂度：时间 O(n)，额外空间 O(1)。

### 7. 删除倒数第 N 个节点：LeetCode 19

使用虚拟头节点和快慢指针：

1. `fast`、`slow` 都从 `dummy` 出发。
2. `fast` 先移动 n 步，使两指针保持 n 个节点的间距。
3. 两指针同步移动，直到 `fast.next` 为 `None`。
4. 此时 `slow` 位于待删除节点的前驱位置。
5. 执行 `slow.next = slow.next.next` 删除目标节点。

虚拟头节点使删除原头节点也能使用统一逻辑。

复杂度：时间 O(n)，额外空间 O(1)。

### 8. 相交链表：LeetCode 160

使用两个指针分别从 `headA`、`headB` 出发：

- 指针到达链表末尾后，切换到另一条链表的头节点。
- 两个指针遍历的总长度都为 `L_A + L_B`。
- 如果存在公共节点，最终会在第一个公共节点相遇；如果不相交，最终同时到达 `None`。

判断相交必须比较节点身份：`pA is pB`，不能只比较节点值。

复杂度：时间 O(m+n)，额外空间 O(1)。

### 9. 环形链表 II：LeetCode 142

使用 Floyd 快慢指针算法，分为两个阶段：

**阶段一：判断是否有环并寻找相遇点**

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break

慢指针每次走一步，快指针每次走两步。有环时两者最终会在环内相遇；无环时快指针会到达 `None`。

**阶段二：寻找环入口**

第一次相遇后，将一个指针重新放回 `head`，另一个留在相遇点。两个指针每次都走一步，再次相遇的位置就是环入口。

设头节点到环入口距离为 a，入口到首次相遇点距离为 b，环长为 b+c。由快慢指针路程关系可得：

    a = (k - 1)(b + c) + c

因此，从头节点走到入口的距离，等于从首次相遇点沿环走到入口的距离再加若干圈环长。

复杂度：时间 O(n)，额外空间 O(1)。

### 10. 回文链表：LeetCode 234

使用快慢指针找到中点，反转后半部分，再比较前后两部分：

1. `slow`、`fast` 从头节点出发，慢指针每次一步、快指针每次两步。
2. 从 `slow` 开始反转后半部分链表。
3. 使用 `left = head` 和 `right = pre`，只需遍历反转后的后半部分进行比较。
4. 如果对应节点值均相同，则为回文链表。

比较时使用 `while right`，因为后半部分长度不会超过前半部分。

注意：该方法会改变链表结构。如果题目或调用场景要求保留原链表，可以在比较后再次反转后半部分以恢复链表。

复杂度：时间 O(n)，额外空间 O(1)。

### 11. 重排链表：LeetCode 143

将链表重排为 `L0 → Ln → L1 → Ln-1 → ...`，分为三个主要步骤：

1. **寻找中点并断开链表**：使用快慢指针找到中点，令 `second = slow.next`，再执行 `slow.next = None`，将链表拆成两部分。
2. **反转后半部分**：复用 206 题的双指针反转方法。
3. **交替合并**：分别保存两个链表的后继节点，再依次连接前半部分节点和反转后的后半部分节点。

合并时先保存 `tmp1 = first.next` 和 `tmp2 = second.next`，避免修改指针后丢失剩余链表。

复杂度：时间 O(n)，额外空间 O(1)。

## 四、易错点

- 虚拟头节点不是实际数据节点，访问第一个真实节点应使用 `dummy.next`。
- 删除节点时检查 `current.next`；删除后不要立即移动 `current`。
- 插入节点时先连接新节点与原后继节点，再修改前驱节点的指向。
- 707 题中，查询索引要求 `index < size`；插入允许 `index == size`。
- 每次成功插入或删除后，都要同步更新 `self.size`。
- 反转链表时必须先保存 `cur.next`，再修改当前节点的指向。
- 两两交换至少需要两个真实节点，奇数个节点时最后一个节点不变。
- 删除倒数第 N 个节点时，快慢指针的先行步数、初始位置和循环终止条件必须配套。
- 相交链表判断节点身份应使用 `is`，不能只比较节点值。
- 环形链表第一次相遇点不一定是环入口，需要第二阶段寻找入口。
- 回文链表使用原地反转时会改变链表结构；需要保留原链表时应恢复后半部分。
- 重排链表时反转前必须断开前后两部分，合并前必须保存后继节点。
- 空链表、单节点、奇偶长度以及头尾边界都应纳入测试。
- 自引用类型注解可使用 `from __future__ import annotations`。

## 五、复习记录

| 日期 | 题目/知识点 | 复习情况 |
|---|---|---|
| 2026-12-23 | 203. 移除链表元素 | 已完成 |
| 2026-12-23 | 707. 设计链表 | 已完成 |
| 2026-12-23 | 206. 反转链表（双指针与头插法） | 已完成 |
| 2026-12-24 | 24. 两两交换链表中的节点 | 已完成 |
| 2026-12-24 | 19. 删除链表的倒数第 N 个结点 | 已完成 |
| 2026-12-24 | 160. 相交链表 | 已完成 |
| 2026-12-24 | 142. 环形链表 II | 已完成 |
| 2026-12-25 | 234. 回文链表（补充练习） | 已完成 |
| 2026-12-25 | 143. 重排链表 | 已完成 |

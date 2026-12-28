class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0)
        dummy.next = head
        cur = dummy

        while cur.next and cur.next.next:
            first = cur.next
            second = first.next

            first.next = second.next
            second.next = first
            cur.next = second

            cur = first

        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:

        if not head:
            return 0
        
        curr = head

        slow, fast = head, head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        curr1 = self.reverse(slow.next)
        slow.next = None

        maxi = 0

        while curr and curr1:
            maxi = max(curr.val + curr1.val, maxi)
            curr = curr.next
            curr1 = curr1.next
        
        return maxi
    
    def reverse(self,head):

        prev = None

        while head:
            next_node = head.next
            head.next = prev
            prev = head
            head = next_node
        
        return prev
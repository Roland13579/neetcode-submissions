# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 2 different nodes can contain the same value
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # DO NOT USE VAL to check and store in hashset, use the ListNode itself to store in hashset
        seen = set()
        curr = head
        while curr:
            if curr in seen:
                return True
            seen.add(curr)
            curr = curr.next
        return False
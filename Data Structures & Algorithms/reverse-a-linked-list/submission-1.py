# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            tmp = curr.next # let temp point to the next node, save checkpoint
            curr.next = prev #reverse the curr pointer to point to prev
            
            #Define the next nodes for reverse
            prev = curr # The new prev will be the current
            curr = tmp # Now will refer to the saved checkpoint by temp
        
        #prev will now be the first node in the reverse seq
        # Eg. 1->2->3   becomes   1<-2<-3(prev)
        return prev
            
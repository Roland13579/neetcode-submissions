# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #list1 and list2 are the heads
        nodezero = ListNode()
        node = nodezero #nodezero is just a checkpoint starting point to return, becuase node will be the last node after all the traversal

        while list1 and list2:
            if list1.val < list2.val:
                node.next = list1
                list1 = list1.next
            else:
                node.next = list2
                list2 = list2.next
            node = node.next
        node.next = list1 or list2 # this is because if either list1 / 2 runs out, the remaining sitll have to be attached
        return nodezero.next
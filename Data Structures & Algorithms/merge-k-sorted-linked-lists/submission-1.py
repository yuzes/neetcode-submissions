# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode(-1)
        curr = dummy
        nodeHeads = []

        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(nodeHeads, (node.val, i, node))
        while nodeHeads:
            val, i, node = heapq.heappop(nodeHeads)
            curr.next = node
            curr = curr.next
            if node.next:
                heapq.heappush(nodeHeads, (node.next.val, i, node.next))
        return dummy.next


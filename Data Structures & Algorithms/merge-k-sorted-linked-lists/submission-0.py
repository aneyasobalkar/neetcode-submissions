# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []
        for linked_list in lists:
            head = linked_list
            while head:
                heap.append(head)
                head = head.next
        heap.sort(key = lambda x: x.val)
        sentinel = ListNode(-1, None)
        head = sentinel
        for node in heap:
            sentinel.next = node 
            sentinel = node
        return head.next

        
        
import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:

        heap = []

        # Put the first node from each list into the heap
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))

        dummy = ListNode(0)
        curr = dummy

        while heap:

            # Get the smallest node
            value, i, node = heapq.heappop(heap)

            # Add it to our merged list
            curr.next = node
            curr = curr.next

            # Add the next node from that same list
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))

        return dummy.next
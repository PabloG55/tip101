class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val: int = val
        self.next: ListNode | None = next

# 1 -> 2 -> 4, 1 -> 3 -> 4
# -1 -> None ->
def merge_sorted_linked_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    curr1 = l1
    curr2 = l2
    dummy = ListNode(-1)
    curr_new = dummy

    while curr1 and curr2:
        if curr1.val <= curr2.val:
            curr_new.next = curr1
            curr1 = curr1.next
        else:
            curr_new.next = curr2
            curr2 = curr2.next
        curr_new = curr_new.next

    if curr1:
        curr_new.next = curr1
    else: 
        curr_new.next = curr2

    return dummy.next


#UNDERSTAND:
#Determine if a linked list has a cycle.
#Example:
#- has_cycle(3 -> 2 -> 0 -> -4, pos = 1) => True (cycle exists)
#- has_cycle(1 -> 2, pos = -1) => False (no cycle)
#- has_cycle(None) => False (empty list)
#Constraints:
#- The number of nodes in the list is in the range [0, 10^4].
#- -10^5 <= Node.val <= 10^5

def has_cycle(head: ListNode | None) -> bool:
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
        
    return False

# TIME COMPLEXITY: O(N)
# SPACE COMPLEXITY: O(1)



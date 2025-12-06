if not head:
		return None

	slow, fast = head
	prev_slow = None

	while fast and fast.next:
		prev_slow = slow
		slow = slow.next
		fast = fast.next.next
	
	prev_slow.next = slow.next
	
	return head

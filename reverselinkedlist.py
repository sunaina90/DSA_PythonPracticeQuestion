class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_linked_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next #save
        curr.next = prev #reverse
        prev = curr #move
        curr = nxt #continue
    return prev

def build_list(values):
    dummy = ListNode()
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next

def to_list(head):
    result=[]
    while head:
        result.append(head.val)
        head = head.next
    return result

def main():
    head = build_list(map(int, input("Enter the values of the linked list separated by spaces: ").split()))
    print("Original linked list:", to_list(head))
    reversed_head = reverse_linked_list(head)
    print("Reversed linked list:", to_list(reversed_head))

if __name__ == "__main__":
    main()
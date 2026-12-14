class ListNode:
    def __init__(self, val, nextNode=None):
        self.val = val
        self.next = nextNode

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        curr = self.head.next
        i = 0
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next
        return -1

    def insertHead(self, val: int) -> None:
        node = ListNode(val)
        node.next = self.head.next
        self.head.next = node
        if not node.next:
            self.tail = node
        

    def insertTail(self, val: int) -> None:
        node = ListNode(val)
        self.tail.next = node
        self.tail = node

    def remove(self, index: int) -> bool:
        curr = self.head
        i = 0

        while i < index and curr:
            curr = curr.next
            i += 1
        
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        else:
            return False

    def getValues(self) -> List[int]:
        curr = self.head.next
        output = []
        while curr:
            output.append(curr.val)
            curr = curr.next
        return output

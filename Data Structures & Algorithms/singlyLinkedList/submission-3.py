class ListNode:
    def __init__(self, val, next_node=None):
        self.next = next_node
        self.data = val

class LinkedList:
    
    def __init__(self):
        self.head = None
    
    def get(self, index: int) -> int:
        currI = 0
        curr = self.head
        

        while currI != index and curr and curr.next:
            curr = curr.next
            currI += 1

        if not curr or currI != index:
            return -1
        return curr.data

    def insertHead(self, val: int) -> None:
        old = self.head
        new = ListNode(val, old)
        self.head = new

    def insertTail(self, val: int) -> None:
        curr = self.head
        while curr and curr.next:
            curr = curr.next
        if curr:
            curr.next = ListNode(val)
        else:
            self.head = ListNode(val)

    def remove(self, index: int) -> bool:
        if not self.head:
            return False
        elif not self.head.next and index > 0:
            return False
        elif index == 0:
            self.head = self.head.next
            return True

        currI = 0
        prev = self.head
        curr = self.head
        while currI != index and curr and curr.next:
            prev = curr
            curr = curr.next
            currI += 1
        
        prev.next = curr.next
        return True

    def getValues(self) -> List[int]:
        output = []
        curr = self.head
        while curr:
            output.append(curr.data)
            curr = curr.next
        return output

class ListNode:
    def __init__(self, val, nextNode=None):
        self.data = val
        self.next = nextNode

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = self.head
    
    def get(self, index: int) -> int:
        currIndex = 0
        node = self.head
        while currIndex != index and node:
            node = node.next
            currIndex += 1
        if node:
            return node.data
        else:
            return -1

    def insertHead(self, val: int) -> None:
        node = ListNode(val)
        if self.head:
            node.next = self.head
            self.head = node
        else:
            self.head = node
            self.tail = node

    def insertTail(self, val: int) -> None:
        node = ListNode(val)
        if self.tail:
            self.tail.next = node
            self.tail = node
        else:
            self.head = node
            self.tail = self.head

    def remove(self, index: int) -> bool:
        if self.head and not self.head.next and index == 0:
            self.head = None
            self.tail = None
            return True

        prev = curr = self.head
        currIndex = 0

        while curr and currIndex != index:
            prev = curr
            curr = curr.next
            currIndex += 1

        if curr:
            if curr == self.tail:
                self.tail = prev
                prev.next = curr.next
                return True
            if curr == self.head:
                self.head = curr.next
                return True
        else:
            return False
        prev.next = curr.next
        return True
        

    def getValues(self) -> List[int]:
        output = []
        head = self.head
        while head:
            output.append(head.data)
            head = head.next
        return output

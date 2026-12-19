class Node:
    def __init__(self, value, next=None,prev=None):
        self.value = value
        self.next = next
        self.prev = prev


class LinkedList:

    def __init__(self, head=None):
        self.head = head

    def createNodeAtEnd(self, value):
        new_node = Node(value)
        node = self.head
        if self.head is None:
            self.head = new_node
            return
        
        while node is not None and node.next is not None:
            node = node.next
        new_node.prev = node
        node.next = new_node

    def createNodeAtStart(self, value):
        new_node = Node(value,self.head)
      
        if self.head is not None:
          self.head.prev = new_node
          
        self.head = new_node
        
     

    def seeLinkedList(self):
        if self.head is None:
            print("Linked list is empty")

        node = self.head
        while node:
            prev_value = node.prev.value if node.prev else None
            next_value = node.next.value if node.next else None
            print(f"Prev: {prev_value} | Current: {node.value} | Next: {next_value}")
            node = node.next

linkl = LinkedList()
linkl.createNodeAtEnd(50)
linkl.createNodeAtEnd(70)
linkl.createNodeAtEnd(80)
linkl.createNodeAtEnd(90)
linkl.createNodeAtStart(40)
linkl.createNodeAtStart(30)
linkl.createNodeAtStart(20)
linkl.seeLinkedList()
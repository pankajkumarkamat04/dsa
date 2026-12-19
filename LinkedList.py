class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:

    def __init__(self, head=None):
        self.head = head

    def createNodeAtEnd(self, value):
        new_node = Node(value)
        node = self.head
        if self.head == None:
            self.head = new_node
            return
        
        while node is not None and node.next is not None:
            node = node.next
        node.next = new_node

    def createNodeAtStart(self, value):
        node = self.head
        new_node = Node(value,node)
        self.head = new_node
        
     

    def seeLinkedList(self):
        if self.head == None:
            print("Linked list is empty")

        ele = []
        node = self.head
        while node:
            ele.append(node.value)
            node = node.next
        print(ele)

linkl = LinkedList()
linkl.createNodeAtEnd(70)
linkl.createNodeAtEnd(80)
linkl.createNodeAtEnd(90)
linkl.createNodeAtEnd(50)
linkl.createNodeAtStart(40)
linkl.createNodeAtStart(30)
linkl.seeLinkedList()
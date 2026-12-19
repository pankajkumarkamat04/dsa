# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        current = dummy
        
        while list1 and list2:
          
            if list1.val > list2.val:
                
                current.next = ListNode(list2.val)
                print(
    f"statement.no = 1 |"
    f"current.val = {current.val if current else None} | "
    f"list1 value = {list1.val if list1 else None} | "
    f"list2 value = {list2.val if list2 else None} | "
    f"next value = {current.next.val if current and current.next else None}"
                )                
                list2 = list2.next
                current = current.next
            elif list2.val > list1.val:
                current.next = ListNode(list1.val)
                print(
    f"statement.no = 2 |"
    f"current.val = {current.val if current else None} | "
    f"list1 value = {list1.val if list1 else None} | "
    f"list2 value = {list2.val if list2 else None} | "
    f"next value = {current.next.val if current and current.next else None}"
                )
                list1 = list1.next
                current = current.next
            else:
              current.next = ListNode(list1.val)
              print(
    f"statement.no = 3 |"
    f"current.val = {current.val if current else None} | "
    f"list1 value = {list1.val if list1 else None} | "
    f"list2 value = {list2.val if list2 else None} | "
    f"next value = {current.next.val if current and current.next else None}"
              )
              list1 = list1.next
              current = current.next
            
        
        # current.next = ListNode(list1.val) if list1 else None
        if list1:
            dummy.next = ListNode(list1.val)
        # current.next = ListNode(list2.val) if list2 else None
        if list2:
                    dummy.next = ListNode(list2.val)
        
        
        
        return dummy.next

node = ListNode(1)
sol = Solution()
result = sol.mergeTwoLists(node, [])
print(result.val)

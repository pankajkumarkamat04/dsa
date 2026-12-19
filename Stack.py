ele = []

def add_in_stack(value):
    ele.append(value)

def remove_in_stack():
    ele.pop()

print(ele)
add_in_stack(10)
add_in_stack(20)
add_in_stack(30)
add_in_stack(40)
add_in_stack(50)
print(ele)
remove_in_stack()
print(ele)

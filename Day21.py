def insert_at_bottom(stack, element):
    if not stack:
        stack.append(element)
        return
    top = stack.pop()
    insert_at_bottom(stack, element)
    stack.append(top)


def reverse_stack(stack):
    if not stack:
        return
    top = stack.pop()
    reverse_stack(stack)
    insert_at_bottom(stack, top)


# ---- Test Cases ----
test_cases = [
    [1, 2, 3, 4],
    [3, 2, 1],
    [5],
    [-5, -10, -15],
    [],
    [3, 3, 3]
]

for inp in test_cases:
    stack = inp[:]  
    reverse_stack(stack)
    print(f"Input: {inp}")
    print(f"Output: {stack}\n")

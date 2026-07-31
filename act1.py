print("STACK FRAME VISUALIZER")

def linear_recursion(n):
    if n == 0:
        return
    print(n, end  = " ")
    linear_recursion(n - 1)

print("Linear recursion: ")
linear_recursion(5)

def tail_recursion(n):
    if n == 0:
        return
    print(n, end = " ")
    tail_recursion(n - 1)

print("\nTail recursion: ")
tail_recursion(5)

def head_recursion(n):
    if n == 0:
        return
    head_recursion(n - 1)
    print(n, end = " ")

print("\nHead recursion: ")
head_recursion(5)

def inc_dec(n):
    if n == 0:
        return
    print(f"Going down: {n}")
    inc_dec(n - 1)
    print(f"Coming up: {n}")

print("\nIncreasing-decreasing: ")
inc_dec(3)

def tree_recursion(n):
    if n == 0:
        return
    print(f"Tree node: {n}")
    tree_recursion(n - 1)
    tree_recursion(n - 1)

print("Tree recursion: ")
tree_recursion(3)

print("SUMMARY: ")
print("Linear recursion: One recursive call at each level")
print("Tail recursion: Work happens before the recursive call")
print("Head recursion: Work happens after the recursive call")
print("Increasing-decreasing: Work happens before and after the recursive call")
print("Tree recursion: More than 1 recursive call at each level")



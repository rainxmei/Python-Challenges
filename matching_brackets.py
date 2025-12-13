bracket = {
    ')': '(',
    '}': '{', 
    ']': '['
}

def match(x):
    stack = []
    for i in x:
        if i in bracket.values():
            stack.append(i)
        if i in bracket:
            if not stack or (stack.pop() != bracket[i]):
                return False
    return not stack            

print(match("())"))
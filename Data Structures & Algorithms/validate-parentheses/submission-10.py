class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        keys = {
            "(" : ")",
            "{" : "}",
            "[" : "]"
        }

        for c in s:
            if c in keys.keys():
                stack.append(c)
            else:
                if stack and keys[stack[-1]] == c:
                    stack.pop()
                else:
                    return False

        print(stack)
        return len(stack) == 0
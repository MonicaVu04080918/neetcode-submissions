class Solution:
    def isValid(self, s: str) -> bool:
        #use a stack to store open brackets
        #if match with a closed bracket in string then pop
        stack = []
        closeToOpen = {")": "(", "]": "[", "}": "{"}

        for i in s:
            if i in closeToOpen:
                if stack and stack[-1] == closeToOpen[i]:
                    stack.pop()
                else:
                    #there is a invalid pair
                    return False
            else:
                stack.append(i)
        return True if not stack else False
                
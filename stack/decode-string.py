def decodeString(self, s: str) -> str:
        stack=[]
        current_s=""
        num=0
        for char in s:
            if char.isdigit():
                num=num * 10 + int(char)
            elif char=="[":
                stack.append((current_s, num))
                current_s=""
                num=0
            elif char=="]":
                prev,count=stack.pop()
                current_s=prev + current_s*count
            else:
                current_s+=char
        return current_s

        

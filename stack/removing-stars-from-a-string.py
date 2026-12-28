def removeStars(self, s: str) -> str:
        result=[]
        for x in s:
            if x != '*':
                result.append(x)
            else:
                result.pop()
        return "".join(result)

def predictPartyVictory(self, senate: str) -> str:
        d_stack=[]
        r_stack=[]
        for i in range(len(senate)):
            if senate[i]=="R":
                r_stack.append(i)
            else:
                d_stack.append(i)
        while d_stack and r_stack:
            x=d_stack.pop(0)
            y=r_stack.pop(0)
            if x < y:
                d_stack.append(x + len(senate))
            else:
                r_stack.append(y + len(senate))
        return "Dire" if d_stack else "Radiant"

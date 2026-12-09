def reverseWords(self, s: str) -> str:
        splitted=s.split()
        i=0
        j=len(splitted)-1
        while i<j:
            old=splitted[i]
            splitted[i]=splitted[j]
            splitted[j]=old
            i+=1
            j-=1
        return " ".join(splitted)

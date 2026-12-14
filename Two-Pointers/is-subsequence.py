def isSubsequence(self, s: str, t: str) -> bool:
        s_i=0
        count=0
        if not s:
            return True
        for i in range(len(t)):
            if len(s)>s_i:
                if t[i]==s[s_i]:
                    count+=1
                    s_i+=1
                
                if count == len(s):
                    return True
        return False

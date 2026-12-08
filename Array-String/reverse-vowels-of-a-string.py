def reverseVowels(self, s: str) -> str:
        vowels = {"A", "E","I","O","U","a","e","i","o","u"}
        
        myvowels=[c for c in s if c in vowels]
        x=len(myvowels)-1
        result=[]
        for i in range(len(s)):
            if s[i] not in vowels:
                result.append(s[i])
            else:
                result.append(myvowels[x])
                x-=1
            
        return "".join(result)

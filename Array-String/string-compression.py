def compress(self, chars: list[str]) -> int:
        current=0
        letter=chars[0]
        count=0
        for i in range(len(chars)):
            if chars[i]==letter:
                count+=1
            else
                chars[current]=letter
                current+=1
                if count > 1:
                    s_count = str(count)
                    chars[current : current + len(s_count)] = s_count
                    current += len(s_count)
                count=1
                letter=chars[i]
        chars[current] = letter
        current += 1
        if count > 1:
            s_count = str(count)
            chars[current : current + len(s_count)] = s_count
            current += len(s_count)

        return current

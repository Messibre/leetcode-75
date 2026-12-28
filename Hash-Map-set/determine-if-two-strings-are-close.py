def closeStrings(self, word1: str, word2: str) -> bool:

        if len(word1) != len(word2):
            return False

        if Counter(word1).keys()!= Counter(word2).keys():
            return False

        letter_occurences1=Counter(word1)
        letter_occurences2=Counter(word2)

        if Counter(letter_occurences1.values()) != Counter(letter_occurences2.values()):
            return False
        return True

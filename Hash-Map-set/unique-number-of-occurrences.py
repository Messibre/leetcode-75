def uniqueOccurrences(self, arr: list[int]) -> bool:
        occurences=Counter(arr)
        uniques=set()
        for i in occurences.values():
            if i in uniques:
                return False
            uniques.add(i)
        return True

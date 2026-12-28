def equalPairs(self, grid: list[list[int]]) -> int:
        count=0
        set_of_tuples = Counter(zip(*grid))
        for i in grid:
            count += set_of_tuples[tuple(i)]
        return count

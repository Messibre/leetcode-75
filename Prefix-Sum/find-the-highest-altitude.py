def largestAltitude(self, gain: list[int]) -> int:
        prefix_sum=0
        maximum=0
        for i in range(len(gain)):
            prefix_sum = prefix_sum + gain[i]
            if prefix_sum > maximum:
                maximum = prefix_sum
        return maximum

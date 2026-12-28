def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        result = []
        for i in asteroids:
            while result and i < 0 and result[-1] > 0:
                if abs(i) > result[-1]:
                    result.pop()
                    continue
                elif abs(i) == result[-1]:
                    result.pop()
                break
            else:
                result.append(i)
                
        return result

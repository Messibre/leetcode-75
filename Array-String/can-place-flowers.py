def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        length  =len(flowerbed)
        i=0
        count=0
        while i < length:
            if flowerbed[i]==0:
                left = i==0 or flowerbed[i-1]==0
                right = i==length-1 or flowerbed[i + 1]==0
                if left and right:
                    count+=1
                    i+=2
                    continue
            i+=1
        return count >= n

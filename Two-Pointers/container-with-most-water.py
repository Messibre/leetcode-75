def maxArea(self, height: list[int]) -> int:
        maxi=0
        left=0
        right=len(height)-1
        k=0
        while k < len(height) and left!=right:
            h=min(height[left],height[right])
            area=h * (right-left)
            if area>maxi:
                maxi=area
            if(height[left] >= height[right]):
                right-=1
            else:
                left+=1
        return maxi

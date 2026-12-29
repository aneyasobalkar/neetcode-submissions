class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # pair: (index, height)
        for i, h in enumerate(heights):
            start = i
            #while we can extend back -> find start point of rectangle
            while stack and stack[-1][1] > h:
                index, height = stack.pop() # this element cant go forward
                maxArea = max(maxArea, height * (i - index))
                start = index
            #append the possibility
            stack.append((start, h))
        #if still in stack, these can extend all the way to the end
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea
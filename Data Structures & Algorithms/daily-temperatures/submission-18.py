class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        dday = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                val, index = stack.pop()
                dday[index] = i - index
            stack.append((t,i))
        return dday
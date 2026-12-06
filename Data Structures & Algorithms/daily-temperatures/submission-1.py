class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        dday = [0 for n in temperatures]
        stack = []
        for i in range(len(temperatures)):
            temp = temperatures[i]
            while len(stack) > 0:
                val, index = stack[-1]
                if val < temp:
                    dday[index] = i - index
                    stack.pop()
                else:
                    break
            stack.append((temp,i))
        return dday
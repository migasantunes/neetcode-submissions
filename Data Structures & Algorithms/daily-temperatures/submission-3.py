class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            temp = temperatures[i]

            if not stack:
                stack.append([temp, i])
                continue
            
            while stack and stack[-1][0] < temp:
                out, idx = stack.pop()
                result[idx] = i - idx
            
            stack.append([temp, i])
    
        return result
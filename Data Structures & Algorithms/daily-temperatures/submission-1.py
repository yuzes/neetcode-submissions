class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # find the next higher value
        # brute force O(n2)
        # monotonic stack, decrease value
        # see a lower value -> don't know about next higher -> push
        # see a higher value -> pop, until see a lower
        stack = []
        result = [0 for _ in temperatures]
        for i in range(len(temperatures)):
            if not stack or temperatures[stack[-1]] >= temperatures[i]:
                stack.append(i)
            else: # see a greater value
                while stack and temperatures[stack[-1]] < temperatures[i]:
                    result[stack[-1]] = i - stack[-1]
                    stack.pop()
                stack.append(i)
        return result
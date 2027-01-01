class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans, tempStack = [0] * len(temperatures), [] 

        for day in range(len(temperatures)):
            temp = temperatures[day]

            while tempStack and temp > tempStack[-1][-1]:
                popped = tempStack.pop()
                ans[popped[0]] = (day - popped[0])

            tempStack.append((day, temperatures[day]))
            # print(tempStack)
            # print(ans)
        
        return ans

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans, tempStack = [0] * len(temperatures), []

        for day in range(len(temperatures)):
            temp = temperatures[day]

            while tempStack and tempStack[-1][-1] < temp:
                ans[tempStack[-1][0]] = day - tempStack[-1][0]
                tempStack.pop()
            
            tempStack.append((day, temp))


        return ans
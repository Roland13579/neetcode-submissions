class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)

        # Rule: 
        # Push only if the day is cooler
        # Pop only if the warmer has been found
        # Pop allows us to focus the item on the top of the stack - which is the day that we have not found a warmer temp
        # Stack stores a pair [index, temp]
        #Index is used to find out the day diff
        stack = []

        for i,t in enumerate(temperatures):
            # stack[-1][0] <- stack[-1]: last elemet, [0]: first element
            # While stack is not empty and if current temp is bigger than the top of stack       
            #stack[-1][0]: index, stack[-1][1]: temperature
            while stack and t > stack[-1][1]:
                popid, poptp = stack.pop() # Remove current
                result[popid] = i - popid
            stack.append((i,t))
        return result
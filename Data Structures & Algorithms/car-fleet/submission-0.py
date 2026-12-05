class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p, s in zip(position, speed)]
        pair.sort(reverse = True) 
        stack = []

        for p, s in pair:
            stack.append((target - p) / s) # append the time to get to the target
            # If the time of the last car is smaller than the time of the second to last car then pop
            # The cars are sorted, largest p first
            # if the end car is less than the car before it, then the car before it will catch up and merge, so pop that car from the stack
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop() 
            
        return len(stack)
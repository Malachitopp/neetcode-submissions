class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start, end = len(gas) - 1, 0 
        # aim, while start and end arent equal, we will check, is the tank empty, if so then start will move, and if not then we will move the end 
        tank = gas[start] - cost[start]
        while start > end:
            if tank < 0:
                start -= 1 
                tank += gas[start] - cost[start] 
            else:
                tank += gas[end] - cost[end] 
                end += 1 
        
        return start if tank >= 0 else -1 
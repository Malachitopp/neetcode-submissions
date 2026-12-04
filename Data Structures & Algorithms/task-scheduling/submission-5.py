class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        taskCounter = {} 
        for task in tasks:
            taskCounter[task] = taskCounter.get(task, 0) + 1 
        occ = [-i for i in taskCounter.values()]
        heapq.heapify(occ)

        q = deque() 
        time = 0 
        output = 0 
        #while theres a running process or a process to be ran 
        while q or occ:
            time += 1 
            if occ:
                mostCommon = heapq.heappop(occ) + 1 
                if mostCommon != 0:
                    q.append([mostCommon, time + n ])

            
            if q and q[0][1] == time:
                process, expiry = q.popleft() 
                heapq.heappush(occ, process )
            
        return time 
        
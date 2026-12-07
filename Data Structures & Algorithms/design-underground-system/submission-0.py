from collections import defaultdict 
from collections import deque 
import heapq 

class UndergroundSystem:
    def __init__(self):
        self.journeyCompleted = defaultdict(list) 
        self.startStations = defaultdict(list)  # id: { station: time }

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        if id in self.startStations[id]:
            return 
        self.startStations[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        if id not in self.startStations:
            return 
        station, startTime = self.startStations[id]
        self.journeyCompleted[(station, stationName)].append(t - startTime) 
        del self.startStations[id] 

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        journeys: list = self.journeyCompleted[(startStation, endStation )]

        total = sum(journeys)
        return total / len(journeys)


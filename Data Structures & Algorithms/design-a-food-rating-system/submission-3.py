from collections import defaultdict

class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.foodToRating = {}
        self.foodToCuisine = {} 
        self.cuisineToHeap = defaultdict(list)

        for i in range(len(foods)):
            self.foodToRating[foods[i]] = ratings[i] 
            self.foodToCuisine[foods[i]] = cuisines[i] 
            heapq.heappush(self.cuisineToHeap[cuisines[i]], (-ratings[i], foods[i]))

    def changeRating(self, food: str, newRating: int) -> None:
        cuisine = self.foodToCuisine[food]
        self.foodToRating[food] = newRating
        heapq.heappush(self.cuisineToHeap[cuisine], (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        heap = self.cuisineToHeap[cuisine]

        while heap:
            rating, food = heap[0] 
            if -rating == self.foodToRating[food]: #foodToRating is always up to date, so if the rating equals it then its correct so you can return. If its not equal then you know its a stale rating and you can pop()  
                return food

            heapq.heappop(heap)

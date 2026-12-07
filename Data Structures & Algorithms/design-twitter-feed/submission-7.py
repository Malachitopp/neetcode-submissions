class Twitter:

    def __init__(self):
        self.following = defaultdict(set) # used to get get all the posts 
        self.posts = defaultdict(list) #userId and all their tweet ids 
        self.time = 0 # decreases for the max heap  

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.time -= 1
        time = self.time
        self.posts[userId].append((time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        maxHeap = [] 
        #we should go through the following of the user. We should get their (time, tweetId) and then we append that to a heap. But we need to check that before we append, that the followerID isnt in deleted. If it is, skip 

        following = self.following[userId] 

        for id in following:
            maxHeap += self.posts[id]
        maxHeap += self.posts[userId] 
        heapq.heapify(maxHeap) 
        ans = [] 
        k = 10 
        while k > 0 and maxHeap:
            ans.append(heapq.heappop(maxHeap))
            k -=1 
        
        return [item[1] for item in ans]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.following[followerId]:
            return 
        self.following[followerId].discard(followeeId)
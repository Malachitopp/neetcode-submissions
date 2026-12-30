class Solution {
public:
    int maxEvents(vector<vector<int>>& events) {
        std::sort(events.begin(), events.end()); 
        std::priority_queue<int, std::vector<int>, std::greater<int>> minHeap;
        
        int i {};
        int output {};
        int day {1};
        while (!minHeap.empty() || i < events.size()) {
            if (minHeap.empty()) {
                day = events[i][0];
            }
            while (i < events.size() && events[i][0] <= day) {
                minHeap.push(events[i][1]);
                ++ i;
            }

            while (!minHeap.empty() && minHeap.top() < day) {
                minHeap.pop();
            }
            if (!minHeap.empty()) {
                minHeap.pop();
                output += 1;
            }

            ++day;
        }

        return output;
    }
};
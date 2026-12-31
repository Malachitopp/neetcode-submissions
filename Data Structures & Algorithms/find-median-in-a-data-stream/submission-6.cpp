class MedianFinder {
private:
    std::priority_queue<int, std::vector<int>, std::greater<int>> right;
    std::priority_queue<int> left;
    int runningSum {};
public:
    MedianFinder() {
        
    }
    
    void addNum(int num) {
        if (left.empty() || num < left.top()) { left.push(num);}
        else { right.push(num); }

        while (left.size() > right.size() + 1) {
            auto toMove = left.top(); left.pop();
            right.push(toMove);
        }
        while (right.size() > left.size() + 1) {
            auto toMove = right.top(); right.pop();
            left.push(toMove);
        }
        runningSum += num;
    }
    
    double findMedian() {
        if ((left.size() + right.size()) % 2 == 1) {
            return left.size() > right.size() ? left.top() : right.top();
        }
        return (left.top() + right.top()) / 2.0;
    }

};
class Solution {
public:
    int visibleMountains(vector<vector<int>>& peaks) {
        std::vector<std::vector<long long>> stack; 
        std::sort(peaks.begin(), peaks.end());
        for (const auto& p: peaks) {
            long long l = p[0] - p[1];
            long long r = p[0] + p[1];
            if (!stack.empty() && stack.back()[0] == l && stack.back()[1] == r) {
                stack.back()[2] = true;
                continue;
            }
            while (!stack.empty() and stack.back()[0] >= l) {
                stack.pop_back();
            }

            if (stack.empty() || stack.back()[1] < r) {
                stack.push_back({l, r , false});
            }
        }

        int output {};
        for (const auto& stackEntry: stack) {
            if (!stackEntry[2]) { ++output; }
        }

        return output;
    }
};

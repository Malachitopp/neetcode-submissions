class Solution {
    std::vector<std::vector<long long>> cache;
public:
    long long maxAlternatingSum(vector<int>& nums) {
        cache.assign(nums.size(), vector<long long>(2, -1));
        return dfs(nums, 0, true);
    }

    long long dfs(std::vector<int>& nums, std::size_t i, bool add) {
        if (i >= nums.size()) {
            return 0;
        }

        if (cache[i][add] != -1) {
            return cache[i][add];
        }

        if (add) {
            cache[i][add] = std::max(dfs(nums, i + 1, false) + nums[i], dfs(nums, i + 1, true));
        }
        else { cache[i][add] = std::max(dfs(nums, i + 1, true) - nums[i], dfs(nums, i + 1, false));}

        return cache[i][add];
    }
};
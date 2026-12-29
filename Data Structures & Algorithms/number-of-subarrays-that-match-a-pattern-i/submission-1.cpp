class Solution {
public:
    int countMatchingSubarrays(vector<int>& nums, vector<int>& pattern) {
        int subarrayLength = pattern.size() + 1;

        // we can do sliding window 
        int output = 0;
        int l {};
        int r{subarrayLength};
        while (r <= nums.size()) {
            std::vector<int> window(nums.begin() + l, nums.begin() + r);
            if (validPattern(window, pattern)) {
                ++output;
            }
            ++r;
            ++l;
        }

        return output;
    }

    bool validPattern(vector<int>& nums, vector<int>& pattern) {
        for (int i {}; i < pattern.size(); ++i) {
            bool up = pattern[i] == 1 ? true : false;
            bool noChange = pattern[i] == 0 ? true: false;
            bool down = pattern[i] == -1 ? true: false;

            if (up) {
                if (nums[i] >= nums[i + 1]) {
                    return false;
                }
            }
            else if (noChange) {
                if (nums[i] != nums[i + 1]) {
                    return false;
                }
            }
            else {
                if (nums[i] <= nums[i + 1]) {
                    return false;
                }
            }
        }
        return true;
    }
};

class Solution {
private: 
    std::unordered_map<int, int> indices;
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {

        for (int i {}; i < nums.size(); ++i) {
            int num = nums[i];
            if (indices.contains(num)) {
                if (i  - indices[num] <= k) {
                    return true;
                }
            }
            indices[num] = i;
        }
        return false;
    }
};
class Solution {
private:
    std::map<std::vector<int>, int> rows;
public:
    int maxEqualRowsAfterFlips(vector<vector<int>>& matrix) {

        for (const auto& row : matrix) {
            rows[row] += 1;
            auto inverseRow = row;
            for (int& x : inverseRow) { x ^= 1; };
            rows[inverseRow] += 1;
        }

        int best = 0;
        for (const auto& [key, count] : rows) {
            best = std::max(best, count);
        }

        return best; 
    }
};

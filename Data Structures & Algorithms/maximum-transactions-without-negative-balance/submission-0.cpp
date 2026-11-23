class Solution {
private:
    std::map<std::pair<int, long long>, int> cache;

public:
    int maxTransactions(vector<int>& transactions) {
        cache.clear();
        return dfs(0, transactions, 0);
    }

    int dfs(int i, vector<int>& transactions, long long balance) {
        if (i >= transactions.size()) {
            return 0;
        }

        auto it = cache.find({i, balance});
        if (it != cache.end()) {
            return it->second;
        }

        int result;
        // ---- your logic, unchanged: this is the part to rethink ----
        if (balance + transactions[i] >= 0) {
            result = 1 + dfs(i + 1, transactions, balance + transactions[i]);
        } else {
            result = dfs(i + 1, transactions, balance);
        }
        // -------------------------------------------------------------

        cache[{i, balance}] = result;
        return result;
    }
};

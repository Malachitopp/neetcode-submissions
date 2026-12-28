class Solution {
    std::set<int> visited;
public:
    vector<int> killProcess(vector<int>& pid, vector<int>& ppid, int kill) {
        std::map<int, std::vector<int>> uniqueCharacters;

        for (auto [pid, parent] : std::views::zip(pid, ppid)) {
            uniqueCharacters[parent].push_back(pid);
        }

        dfs(kill, visited, uniqueCharacters);

        std::vector<int> output;
        for (const auto& node : visited) {
            output.push_back(node);
        }

        return output;

    }

    void dfs(int node, std::set<int>& visited, std::map<int, std::vector<int>>& uniqueCharacters) {
        visited.insert(node);

        for (const auto& nei : uniqueCharacters[node]) {
            if (visited.contains(nei)) {
                continue;
            }
            dfs(nei, visited, uniqueCharacters);
        }

    }

};

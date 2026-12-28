class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        std::unordered_map<char, int> uniqueCharacters;
        int longest {};
        int l = 0;
        int r = 0;

        while (r < s.size()) {
            if (uniqueCharacters.contains(s[r])) {
                if (l < uniqueCharacters[s[r]] + 1) {
                    l = uniqueCharacters[s[r]] + 1;
                }
                else {
                    l = l;
                }
            }
            uniqueCharacters[s[r]] = r;
            longest = std::max(longest, r - l + 1);
            ++r;
        }

        return longest;
    }
};
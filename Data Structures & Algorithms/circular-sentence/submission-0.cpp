class Solution {
public:
    bool isCircularSentence(string sentence) {
        if (sentence.front() != sentence.back() ) { return false; }
        // call split or whatever it is in c++ to get an array, and then go through while i < len(array) and check if the next one starts with the end of the current one
        std::istringstream iss(sentence);
        std::vector<std::string> parts;
        std::string token;
        while (std::getline(iss, token, ' ')) {
            parts.push_back(token);
        }

        std::uint8_t end = parts.size() - 1;


        std::uint8_t start {};
        while (start < parts.size()) {
            if (start == end) {
                if (parts[0].front() != parts[end].back()) { return false;}
            }
            else if (parts[start].back() != parts[start + 1][0]) {
                return false;
            }
            ++start; 
        }

        return true;
    }
};

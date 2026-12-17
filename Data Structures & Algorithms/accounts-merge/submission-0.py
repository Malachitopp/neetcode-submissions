class Union:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x 
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y) 
        if rx != ry:
            self.parent[rx] = self.parent[ry]
        

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = Union() 

        names = {}                           # email: name

        for account in accounts:
            for email in account[1:]:
                names[email] = account[0]    # add this line
                if email not in uf.parent:
                    uf.parent[email] = email
                uf.union(account[1], email)

        mapping = defaultdict(list)          # root email: all emails in that group

        for email in uf.parent:              # every distinct email
            root = uf.find(email)
            mapping[root].append(email)

        output = []
        for root, emails in mapping.items():
            output.append([names[root]] + sorted(emails))

        return output
       
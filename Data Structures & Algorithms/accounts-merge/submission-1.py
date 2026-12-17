class Union:
    def __init__(self):
        self.parent = {}
        self.size = {}
    def add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.size[x] = 1

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x 
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y) 
        if rx == ry:
            return False 
        if self.size[rx] < self.size[ry]:
            rx, ry=ry, rx
        self.size[rx] += self.size[ry] 
        self.parent[ry] = rx 
        return True 
        

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = Union() 

        # we want to create a map from the account name to its emails
        # we will get the root of every group and then we will assign that to the account 

        for account in accounts:
            for email in account[1:]:
                if email not in uf.parent:
                    uf.add(email)
                uf.union(account[1], email) # will create the groups 

        group = defaultdict(list) 
        for email in uf.parent:
            root = uf.find(email) 
            group[root].append(email) 
        
        output = []
        added = set( )
        for account in accounts:
            for email in account[1:]:
                if email in group and email not in added:
                    output.append([account[0]] + group[email])
                    added.add(email)

        return output 

        


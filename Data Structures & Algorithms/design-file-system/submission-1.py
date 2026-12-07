class FileSystem:

    def __init__(self):
        self.filesys = {} # path: value 
        
    def createPath(self, path: str, value: int) -> bool: # we should walk through, O(n) and then use the delimiters to check if each delimited path is in parents
        if not path or path[0] != "/" or path[-1] == "/" or path in self.filesys:
            return False 
        i = len(path) -1 
        while i >= 0 and path[i] != '/':
            i -= 1 
        parent = path[:i]
        if parent not in self.filesys and parent:
            return False
            
        self.filesys[path] = value 
        return True
            

    def get(self, path: str) -> int:
        return self.filesys.get(path, -1)


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.createPath(path,value)
# param_2 = obj.get(path)

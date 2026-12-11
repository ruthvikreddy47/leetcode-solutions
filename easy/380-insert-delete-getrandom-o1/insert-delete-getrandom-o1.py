class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.location = {}
        self.idx = 0
        

    def insert(self, val: int) -> bool:
        if val in self.location:
            return False
        self.nums.append(val)
        self.location[val] = self.idx
        self.idx += 1

        return True
        

    def remove(self, val: int) -> bool:
        if val not in self.location:
            return False
        
        index = self.location.get(val)
        last_val = self.nums[self.idx - 1]
        self.nums[index] = last_val
        self.nums[self.idx - 1] = val
        self.location[last_val] = index
        del self.location[val]
        self.nums.pop()
        self.idx -= 1

        return True


        

    def getRandom(self) -> int:
        return random.choice(self.nums)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
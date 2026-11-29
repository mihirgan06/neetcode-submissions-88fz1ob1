class TimeMap:
    '''
        Design a time based key value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp
        
        void set(string key, string value, int timestamp) --> stores the key with the value value at the given timestamp

        get(key, timstamp) --> returns a value such that set was called previously with the timestamp-prev <= timetamp
        

        set("foo", "bar", 1)
set("foo", "hello", 4)
set("foo", "world", 7)
set("apple", "red", 9)

foo --> bar (time 1), hello (time 4), world (time 7)
    '''

    def __init__(self):
        self.store = defaultdict(list)

        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.store.get(key, [])
        res = ""
        l,r = 0, len(values) - 1
        while l <= r:
            mid = (l + r) // 2
            time, val = values[mid]
            if time <= timestamp:
                res = val
                l = mid + 1
            else:
                r = mid - 1
        return res
                
                
        

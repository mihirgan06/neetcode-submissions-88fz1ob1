class TimeMap:
    '''
        Time based key-value data structure
        multiple values for same key at different timestamps
        and retrieve the key's value at a certain timestamp

        use a hashmap 
        set --> stores the keu key with the value at tej given time timestamp
        get --> return the value stored for this key at the lates ttime at or before timestamp ==> "" if no such value exists
        set --> O(1)
        get --> O(log n)
        we should be binary searhing on timestamps

    '''

    def __init__(self):
        self.timemap = defaultdict(list) #the hashtable should store key mappong to value and timestamp
        #key could map to a lsit of timestamp and value
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([value, timestamp])
        
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.timemap.get(key, [])
        res = ""
        l, r = 0, len(values) - 1
        while l <= r:
            mid = (l + r) // 2
            val, time = values[mid]
            if time <= timestamp:
                res = val
                l = mid + 1
            else:
                r = mid - 1
        return res
                
            

        

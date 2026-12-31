class TimeMap:
    '''
        Time based key value data structure

        time map stores key --> value, timestamp
    '''

    def __init__(self):
        self.timemap = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        #now we binary search on the timestamps
        values = self.timemap.get(key, [])
        res = ""
        
        l, r = 0, len(values) - 1
        while l <= r:
            mid = (l + r) // 2
            value, time = values[mid]
            if time <= timestamp:
                res = value
                l = mid + 1
            else:
                r = mid - 1
        return res
        

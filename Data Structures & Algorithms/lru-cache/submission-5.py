class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    '''
        LRU cache --> folllowing operations

        Initialize the LRY cache of size capacity
        get(int key) --> return the value corresponding to the key if the key exists else -1

        put(int key, int value) --> update the value of the key if the key exists otherwise add the key-value pair to the cache
        here is where we check against the capcity and remove the LRU key

        have the left side of the list refer to the LRU and right side refer to the right side

        when we use get or put the key-value goes into the right isde


        start with a doubly linkedlist

        so the keys of the hashmap map to the nodes



    '''

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        #make a left side and a right side
        self.left = Node(0, 0) #key of 0 val of 0
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

        
    #get should return the value corresponding to key biut alsp should move the key value we just accessed to the righjt of the list
    def remove(self, node):
        #should remove the node
        prv = node.prev
        nxt = node.next
        node.prev = None
        prv.next = nxt
        nxt.prev = prv
    
    def insert(self, node):
        #insert on the right most side
        prv = self.right.prev
        nxt = prv.next

        prv.next = node
        node.next = nxt
        node.prev = prv
        nxt.prev = node

        



             

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            
            return self.cache[key].val
    #put should update the value of the key if the key exists
    #and then it should move the node to the right

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        
        

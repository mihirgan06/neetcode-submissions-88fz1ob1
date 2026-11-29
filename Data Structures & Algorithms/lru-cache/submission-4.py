class ListNode:
    def __init__(self,key, value):
        self.key = key
        self.value = value
        #start with next and prev pointing to null
        self.next = None
        self.prev = None
class LRUCache:
    '''
        LRUCache
        get(int key) --> returns the value corresponding to the key if it exists otherwise it returns -`
        put(int key, int value) --> updates the value of the key if the key exists
        otehrwise add the keyvalue pair to the cache

        get and put should be O(1) operations


        we need a hashmap for get and put 

        and a doubly linked list to have the LRU side and MRU side
        we evict from the LRU side
        a key is considered used if get or put are called on it
        each node is a key, value pair
        

    '''

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        #the left side is the lRU boundary
        self.left = ListNode(0, 0)
        self.right = ListNode(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
    #helper functions
    def remove(self, node):
        #remove any node from the list
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    #insert at the MRU side, anytime we add a node we want to add to the right


    def insert(self, node):
        prev = self.right.prev
        nxt = self.right
        #handle the prev logic
        prev.next = node
        node.prev = prev
        
        node.next = nxt
        nxt.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:

            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = ListNode(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.capacity:
            #remove from list and delete the LRU from the cache
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]    
            
        

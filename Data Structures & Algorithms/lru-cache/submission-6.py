

'''
    key --> Node
    LRUCache(int capacity) --> Initialize the LRU cache of sizxe capacity
    get(int key ) --> return the value corresponding to the key
    put (int key, int value) --> update the value of the key if the key exists othjerwise add the key-value pair to the cache
    check capacity if it exceeds remove LRU


    Left side of doubly linked list is the LRU side
    right side is MRU
    if we call get or put --> move to the MRU
    each node has a key and value

'''
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        #initalize two empty left and right nodes
        self.left = Node(0,0)
        self.right = Node(0,0)
        #wire self.left to self.right and vice versa
        self.left.next = self.right
        self.right.prev = self.left
    '''
        if get or put is used we need to move the node to the ride side
        define insert and remove
        remove should remove a node from any position
        insert should insert a node right before the right boundary

    '''
    def remove(self, node):
        prv = node.prev
        nxt = node.next
        prv.next = nxt
        nxt.prev = prv
    def insert(self, node):
        #insert the node on the right most side
        prv = self.right.prev
        nxt = self.right
        prv.next = node
        node.prev = prv
        node.next = nxt
        nxt.prev = node



    def get(self, key: int) -> int:
        #get should return the value correspomnding to the key if the key exists else return -1
        if key not in self.cache:
            return -1
        else:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value


        
        

    def put(self, key: int, value: int) -> None:
        #update the value of the key if the key exists
        #else add the key-value pair to the cache
        #if the intro causes the cache to exceed capacity remove lru
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        
            
        






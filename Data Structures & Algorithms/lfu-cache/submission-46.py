class Node:
    def __init__(self, key=0, value=0):
        self.next = None
        self.pre = None
        self.freq = 1
        self.key = key
        self.val = value

class DoublyLinkedList:
    def __init__(self):
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.pre = self.left
        self.size = 0

    def add(self, node):
        pre = self.right.pre
        pre.next = node
        node.pre = pre
        node.next = self.right
        self.right.pre = node
        self.size += 1




    def remove(self, node):
        pre = node.pre
        n = node.next
        pre.next = n
        n.pre = pre
        self.size -= 1 



class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.min_freq = 0
        self.freq = {}
        self.cap = capacity



    def update_freq(self, node):
        old_freq = node.freq
        self.freq[old_freq].remove(node)

        if old_freq == self.min_freq and self.freq[self.min_freq].size == 0:
            self.min_freq += 1

        
        new_freq = node.freq + 1
        node.freq = new_freq
        if new_freq not in self.freq:
            self.freq[new_freq] = DoublyLinkedList()
        self.freq[new_freq].add(node)        
            



        

    def get(self, key: int) -> int:
        if key not in self.cache:

            return -1

        node = self.cache[key]  
        self.update_freq(node)
        return node.val  
            
        

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:  # Fix 3: handle 0 capacity
            return
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.update_freq(node)
            return
        else:
            if len(self.cache) == self.cap:
                ltr = self.freq[self.min_freq]
                ntr = ltr.left.next
                ltr.remove(ntr)
                del self.cache[ntr.key]
                if self.freq[self.min_freq].size == 0:
                    self.min_freq += 1

            node = Node(key, value)
            self.cache[key] = node
            if 1 not in self.freq:
                self.freq[1] = DoublyLinkedList()
            self.freq[1].add(node)
            self.min_freq = 1    





        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
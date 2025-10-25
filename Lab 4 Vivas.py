class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

#insert node beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
        else:
            self.tail = new_node
        self.head = new_node

#insert node end 
    def insert_end(self, data):
        new_node = Node(data)
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node
            
#remove from beginning
    def remove_beginning(self):
        if not self.head:
            return None
        
        removed_data = self.head.data
        self.head = self.head.next
        
        if not self.head:
            self.tail = None
            
        return removed_data
    
#remove from end
    def remove_ending(self):
        if not self.head:
            return None
        
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            self.tail = None
            return removed_data
        
        current = self.head
        while current.next.next:
            current = current.next
            
        removed_data = current.next.data
        current.next = None
        self.tail = current
        return removed_data

#remove specific thing yes
    def remove_at(self, data):
        if not self.head:
            return None
        
        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            if not self.head:
                self.tail = None
            return removed_data

        current = self.head
        while current.next:
            if current.next.data == data:
                removed_data = current.next.data
                current.next = current.next.next
                if not current.next:
                    self.tail = current
                return removed_data
            current = current.next
        
        return None

#return data in list
    def display_list(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items
    
#list
goated_animes = LinkedList()
goated_animes.insert_end("The Eminence in Shadow")
goated_animes.insert_end("The Saga of Tanya the Evil")
goated_animes.insert_beginning("That Time I Got Reincarnated as a Slime")
goated_animes.insert_end("Miss Kobayashi's Dragon Maid")
goated_animes.insert_end("Uma Musume: Pretty Derby")

print(goated_animes.remove_beginning())
print(goated_animes.remove_ending())
print(goated_animes.remove_at("Uma Musume: Pretty Derby"))
print(goated_animes.remove_at("Sword Art Online"))

print(goated_animes.display_list())
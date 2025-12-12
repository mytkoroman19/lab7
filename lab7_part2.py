class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class RequestQueue:

    def __init__(self):
        self.first = None
        self.second = None

    def add_request(self, request):
        new_node = Node(request)

        if self.first is None:
            self.first = self.second = new_node
        else:  
            self.second.next = new_node
            self.second = new_node     

    def process_request(self):
        if self.first is None:
            print("The queue is empty")
            return None
        
        processed = self.first.data
        self.first = self.first.next

        if self.first is None:
            self.second = None

        print(f'{processed}')
        return processed
    

    def show_queue(self):
        """Виводить всі запити в черзі"""
        current = self.first
        if current is None:
            print("Черга порожня")
            return

        print("Поточна черга запитів:")
        while current:
            print(' ', current.data)
            current = current.next

if __name__ == "__main__":            


queue = RequestQueue()

queue.add_request("1: Отримання даних")
queue.add_request("2: Авторизація")
queue.add_request("3: Оновлення профілю")

queue.show_queue()

queue.process_request()
queue.process_request()

queue.show_queue()

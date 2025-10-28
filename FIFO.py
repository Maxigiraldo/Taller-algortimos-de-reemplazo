class FIFO():
    def __init__(self):
        self.queue = []
        self.faults = 0
    
    def add(self, page, cells):
        '''
        Adds pages to the FIFO queue and counts page faults.
        
        Args:
            page (string): String with pages to be added.
        '''
        for p in page:
            if p in self.queue:
                print(f"Page {p} in the queue.")
            elif len(self.queue) < cells:
                self.queue.append(p)
                self.faults += 1
            elif p not in self.queue:
                print(f"Replace {self.queue.pop(0)} for {p}")
                self.queue.append(p)
                self.faults += 1
            print(f"Current Queue: {self.queue}")
            
    def return_faults(self):
        '''
        Returns the number of page faults.
        Returns:
            int: Number of page faults.
        '''
        return self.faults
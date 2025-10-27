class BIT():
    def __init__(self):
        self.queue = []
        self.faults = 0
        self.reference_bit = None  
        self.timestamps = [] # To track the age of pages
        self.time = 0  # Logical time to track page age
        
    def add(self, page):
        '''
        Adds pages to the BIT queue and counts page faults.
        
        Args:
            page (string): String with pages to be added.
        '''
        for p in page:
            if p in self.queue:
                page_index = self.queue.index(p)
                self.reference_bit = page_index
                print(f"Page {p} hit. Bit moved to position {page_index}.")
            elif len(self.queue) < 3:
                # Queue not full - simply add the page
                self.queue.append(p)
                self.timestamps.append(self.time)
                self.time += 1
                self.faults += 1
                print(f"Page {p} added to queue.")
            else:
                oldest_index = self.timestamps.index(min(self.timestamps))

                if self.reference_bit == oldest_index:
                    temp_timestamps = self.timestamps.copy()
                    temp_timestamps[oldest_index] = float('inf') # Remove oldest from consideration
                    replace_index = temp_timestamps.index(min(temp_timestamps)) # Find next oldest
                    print(f"Oldest (pos {oldest_index}, page {self.queue[oldest_index]}) has bit, loses it.")
                    print(f"Replace next oldest at position {replace_index} (page {self.queue[replace_index]}) for {p}")
                else:
                    replace_index = oldest_index
                    print(f"Replace oldest at position {replace_index} (page {self.queue[replace_index]}) for {p}")
                
                # Reemplazo común para ambos casos
                self.queue[replace_index] = p
                self.timestamps[replace_index] = self.time
                self.time += 1
                self.reference_bit = None
                self.faults += 1

                
            print(f"Current Queue: {self.queue}, Bit at: {self.reference_bit if self.reference_bit is not None else 'None'}, Timestamps: {self.timestamps}")
    
    def return_faults(self):
        '''
        Returns the number of page faults.
        
        Returns:
            int: Number of page faults.
        '''
        return self.faults
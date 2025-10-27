class BIT():
    def __init__(self):
        self.queue = []
        self.faults = 0
        self.reference_bit = None  # Índice de la página que tiene el bit
        self.timestamps = []  # Orden de entrada de cada página
        self.time = 0  # Contador de tiempo
        
    def add(self, page):
        '''
        Adds pages to the BIT queue and counts page faults.
        
        Args:
            page (string): String with pages to be added.
        '''
        for p in page:
            if p in self.queue:
                # Page hit - esta página obtiene el bit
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
                # Queue full - find oldest page
                oldest_index = self.timestamps.index(min(self.timestamps))
                
                if self.reference_bit == oldest_index:
                    # El más antiguo tiene el bit - pierde segunda oportunidad
                    # Buscar el SIGUIENTE más antiguo
                    temp_timestamps = self.timestamps.copy()
                    temp_timestamps[oldest_index] = float('inf')  # Excluir el que tiene bit
                    next_oldest_index = temp_timestamps.index(min(temp_timestamps))
                    
                    print(f"Oldest (pos {oldest_index}, page {self.queue[oldest_index]}) has bit, loses it.")
                    print(f"Replace next oldest at position {next_oldest_index} (page {self.queue[next_oldest_index]}) for {p}")
                    self.queue[next_oldest_index] = p
                    self.timestamps[next_oldest_index] = self.time
                    self.time += 1
                    self.reference_bit = None
                    self.faults += 1
                else:
                    # El más antiguo NO tiene el bit - sale normalmente
                    print(f"Replace oldest at position {oldest_index} (page {self.queue[oldest_index]}) for {p}")
                    self.queue[oldest_index] = p
                    self.timestamps[oldest_index] = self.time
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
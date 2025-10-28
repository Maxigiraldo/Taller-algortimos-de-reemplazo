from current_output import CurrentOutput

class BIT():
    def __init__(self):
        self.queue = []
        self.faults = 0
        self.reference_bit = None  
        self.timestamps = [] # To track the age of pages
        self.time = 0  # Logical time to track page age
        self.history = []
        
    def add(self, page, cells):
        '''
        Añade páginas a la cola BIT y cuenta los fallos de página.
        
        Args:
            page (string): Cadena con páginas a ser añadidas.
            cells (int): Número de celdas en la cola.
            
        Returns:
            list: Lista de objetos CurrentOutput representando el historial de operaciones.
        '''
        self.history = []
        for p in page:
            is_fault = False
            replaced_page = None
            
            if p in self.queue:
                # Page hit - update reference bit
                page_index = self.queue.index(p)
                self.reference_bit = page_index
            elif len(self.queue) < cells:
                # Queue not full - simply add the page
                self.queue.append(p)
                self.timestamps.append(self.time)
                self.time += 1
                self.faults += 1
                is_fault = True
            else:
                # Cola llena, encontrar página más antigua a remplazar
                oldest_index = self.timestamps.index(min(self.timestamps))

                if self.reference_bit == oldest_index:
                    # El mas biejo tiene un bit de referencia, 
                    # Encontrar el siguiente más viejo para reemplazar
                    temp_timestamps = self.timestamps.copy()
                    temp_timestamps[oldest_index] = float('inf') # Quitar el mas viejo actual
                    replace_index = temp_timestamps.index(min(temp_timestamps)) # Encontrar nuevo mas viejo
                    replaced_page = self.queue[replace_index]
                else:
                    # Remplazar el mas viejo
                    replace_index = oldest_index
                    replaced_page = self.queue[replace_index]
                
                self.queue[replace_index] = p
                self.timestamps[replace_index] = self.time
                self.time += 1
                self.reference_bit = None
                self.faults += 1
                is_fault = True

            # Crear y almacenar estado actual
            current_state = CurrentOutput(
                current_page=p,
                queue=self.queue,
                is_fault=is_fault,
                replaced_page=replaced_page,
                bit_position=self.reference_bit
            )
            self.history.append(current_state)
            
        return self.history
    
    def return_faults(self):
        '''
        Devuelve el número de fallos de página.
        
        Returns:
            int: Número de fallos de página.
        '''
        return self.faults
        
    def get_history(self):
        '''
        Devuelve el historial de operaciones.
        
        Returns:
            list: Lista de objetos CurrentOutput.
        '''
        return self.history
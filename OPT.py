from current_output import CurrentOutput

class OPT:
    def __init__(self):
        self.queue = []
        self.faults = 0
        self.history = []

    def add(self, pages, cells):
        '''
        Añade páginas a la cola OPT y cuenta los fallos de página.
        
        Args:
            pages (string): Cadena con páginas a ser añadidas.
            cells (int): Número de celdas en la cola.
            
        Returns:
            list: Lista de objetos CurrentOutput representando el historial de operaciones.
        '''
        self.history = []
        for i, p in enumerate(pages):
            is_fault = False
            replaced_page = None
            
            if p in self.queue:
                # No fault, page already in queue
                pass
            elif len(self.queue) < cells:
                # Queue not full, add page
                self.queue.append(p)
                self.faults += 1
                is_fault = True
            else:
                # Queue full, find optimal page to replace
                future = pages[i+1:]
                farthest_index = -1
                page_to_remove = None

                for page in self.queue:
                    if page not in future:
                        page_to_remove = page
                        break
                    else:
                        idx = future.index(page)
                        if idx > farthest_index:
                            farthest_index = idx
                            page_to_remove = page

                self.queue.remove(page_to_remove)
                self.queue.append(p)
                self.faults += 1
                is_fault = True
                replaced_page = page_to_remove

            # Create and store the current state
            current_state = CurrentOutput(
                current_page=p,
                queue=self.queue,
                is_fault=is_fault,
                replaced_page=replaced_page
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

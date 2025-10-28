from current_output import CurrentOutput

class FIFO():
    def __init__(self):
        self.queue = []
        self.faults = 0
        self.history = []
    
    def add(self, page, cells):
        '''
        añade paginas a la fila.
        
        Argumentos:
            page (string): la cadena con las paginas a ser procesadas.
            cells (int): número de celdas disponibles en la fila.
            
        Returns:
            list: Lista de CurrentOutput con el historial de operaciones.
        '''
        self.history = []
        for p in page:
            is_fault = False
            replaced_page = None
            
            if p in self.queue:
                # No es falla, ya está en la fila
                pass
            elif len(self.queue) < cells:
                # Cola no llena aún, agregar fallo
                self.queue.append(p)
                self.faults += 1
                is_fault = True
            elif p not in self.queue:
                # Cola llena, reemplazar página más antigua (FIFO)
                replaced_page = self.queue.pop(0)
                self.queue.append(p)
                self.faults += 1
                is_fault = True
            
            # Crear y almacenar el estadoa actual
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
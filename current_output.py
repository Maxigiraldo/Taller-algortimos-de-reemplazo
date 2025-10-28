class CurrentOutput:
    """
    Clase que almacena el estado actual de una iteración en los algoritmos de reemplazo de páginas.
    """
    def __init__(self, current_page, queue, is_fault=False, replaced_page=None, bit_position=None):
        """
        Inicializa una instancia de CurrentOutput.
        
        Argumentos:
            current_page (str): La página que se está procesando actualmente.
            queue (list): El estado actual de la cola de páginas.
            is_fault (bool): Indica si ocurrió un fallo de página.
            replaced_page (str, optional): La página que fue reemplazada (si hubo fallo).
            bit_position (int, optional): La posición del bit de referencia (para algoritmo BIT).
        """
        self.current_page = current_page
        self.queue = queue.copy()  # Hacemos una copia para evitar referencias
        self.is_fault = is_fault
        self.replaced_page = replaced_page
        self.bit_position = bit_position
    
    def __str__(self):
        """
        Representación en cadena del estado actual.
        
        Returns:
            str: Representación del estado actual.
        """
        result = f"Página: {self.current_page}, Cola: {self.queue}"
        if self.is_fault:
            result += f", Fallo: Sí"
            if self.replaced_page:
                result += f", Reemplazada: {self.replaced_page}"
        else:
            result += f", Fallo: No"
        
        if self.bit_position is not None:
            result += f", Bit en: {self.bit_position}"
            
        return result
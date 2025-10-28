import tkinter as tk
from gui import PageReplacementGUI
from FIFO import FIFO
from OPT import OPT
from BIT import BIT

def run_console_mode():
    """Ejecuta los algoritmos en modo consola"""
    fifo = FIFO()
    opt = OPT()
    bit = BIT()
    pages = "123124321532132143"
    cells = 3
    print("FIFO Page Replacement:")
    fifo_history = fifo.add(pages, cells)
    for state in fifo_history:
        print(state)
    print(f"Total faults FIFO: {fifo.return_faults()}\n")
    
    print("\nOPT Page Replacement:")
    opt_history = opt.add(pages, cells)
    for state in opt_history:
        print(state)
    print(f"Total faults OPT: {opt.return_faults()}\n")
    
    print("\nBIT Page Replacement:")
    bit_history = bit.add(pages, cells)
    for state in bit_history:
        print(state)
    print(f"Total faults BIT: {bit.return_faults()}\n")

def run_gui_mode():
    """Ejecuta la interfaz gráfica"""
    root = tk.Tk()
    app = PageReplacementGUI(root)
    root.mainloop()

def main():
    """Función principal que decide el modo de ejecución"""
    # Por defecto, ejecutamos la interfaz gráfica
    run_gui_mode()
    
    # Para ejecutar en modo consola
    # run_console_mode()

if __name__ == "__main__":
    main()
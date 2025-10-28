import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from FIFO import FIFO
from OPT import OPT
from BIT import BIT

class PageReplacementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Algoritmos de Reemplazo de Páginas")
        self.root.geometry("500x300")
        self.root.resizable(True, True)
        
        # Variables
        self.page_sequence = tk.StringVar()
        self.cells_count = tk.StringVar(value="3")  # Valor predeterminado: 3 celdas
        
        # Crear widgets
        self.create_widgets()
        
    def create_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_label = ttk.Label(main_frame, text="Simulador de Algoritmos de Reemplazo de Páginas", 
                               font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Frame para entradas
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=10)
        
        # Secuencia de páginas
        ttk.Label(input_frame, text="Secuencia de páginas:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(input_frame, textvariable=self.page_sequence, width=30).grid(row=0, column=1, padx=5)
        
        # Número de celdas
        ttk.Label(input_frame, text="Número de celdas:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Spinbox(input_frame, from_=1, to=10, textvariable=self.cells_count, width=5).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Botones
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Ejecutar Simulación", command=self.run_simulation).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Limpiar", command=self.clear_inputs).pack(side=tk.LEFT, padx=5)
        
    def clear_inputs(self):
        """Limpia los campos de entrada"""
        self.page_sequence.set("")
        self.cells_count.set("3")
        
    def validate_inputs(self):
        """Valida los datos de entrada"""
        # Verificar que la secuencia no esté vacía
        if not self.page_sequence.get().strip():
            messagebox.showerror("Error", "La secuencia de páginas no puede estar vacía")
            return False
        
        # Verificar que la secuencia solo contenga dígitos
        if not self.page_sequence.get().isdigit():
            messagebox.showerror("Error", "La secuencia de páginas debe contener solo dígitos")
            return False
        
        # Verificar que el número de celdas sea válido
        try:
            cells = int(self.cells_count.get())
            if cells < 1 or cells > 10:
                messagebox.showerror("Error", "El número de celdas debe estar entre 1 y 10")
                return False
        except ValueError:
            messagebox.showerror("Error", "El número de celdas debe ser un número entero")
            return False
            
        return True
        
    def run_simulation(self):
        """Ejecuta la simulación con los algoritmos de reemplazo"""
        if not self.validate_inputs():
            return
            
        # Obtener valores
        pages = self.page_sequence.get()
        cells = int(self.cells_count.get())
        
        # Ejecutar algoritmos
        fifo = FIFO()
        opt = OPT()
        bit = BIT()
        
        fifo_history = fifo.add(pages, cells)
        opt_history = opt.add(pages, cells)
        bit_history = bit.add(pages, cells)
        
        # Mostrar resultados
        self.show_results(fifo_history, opt_history, bit_history, fifo.return_faults(), opt.return_faults(), bit.return_faults())
    
    def show_results(self, fifo_history, opt_history, bit_history, fifo_faults, opt_faults, bit_faults):
        """Muestra los resultados en una nueva ventana"""
        results_window = tk.Toplevel(self.root)
        results_window.title("Resultados de la Simulación")
        results_window.geometry("800x600")
        
        # Crear notebook (pestañas)
        notebook = ttk.Notebook(results_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña para FIFO
        fifo_tab = ttk.Frame(notebook)
        notebook.add(fifo_tab, text="FIFO")
        self.create_result_tab(fifo_tab, fifo_history, fifo_faults, "FIFO")
        
        # Pestaña para OPT
        opt_tab = ttk.Frame(notebook)
        notebook.add(opt_tab, text="OPT")
        self.create_result_tab(opt_tab, opt_history, opt_faults, "OPT")
        
        # Pestaña para BIT
        bit_tab = ttk.Frame(notebook)
        notebook.add(bit_tab, text="BIT")
        self.create_result_tab(bit_tab, bit_history, bit_faults, "BIT")
        
        # Botón para exportar resultados
        export_frame = ttk.Frame(results_window)
        export_frame.pack(pady=10)
        
        ttk.Button(export_frame, text="Exportar Resultados", 
                  command=lambda: self.export_results(fifo_history, opt_history, bit_history)).pack()
    
    def create_result_tab(self, tab, history, faults, algorithm_name):
        """Crea el contenido de una pestaña de resultados"""
        # Frame superior para información general
        info_frame = ttk.Frame(tab)
        info_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(info_frame, text=f"Algoritmo: {algorithm_name}", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=10)
        ttk.Label(info_frame, text=f"Total de fallos: {faults}", font=("Arial", 12)).pack(side=tk.RIGHT, padx=10)
        
        # Crear tabla de resultados
        columns = ("Paso", "Página", "Cola", "Fallo", "Reemplazada")
        
        if algorithm_name == "BIT":
            columns = ("Paso", "Página", "Cola", "Fallo", "Reemplazada", "Bit en")
        
        tree = ttk.Treeview(tab, columns=columns, show="headings")
        
        # Configurar encabezados
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor=tk.CENTER)
        
        # Insertar datos
        for i, state in enumerate(history, 1):
            values = [
                i,
                state.current_page,
                ", ".join(state.queue),
                "❌" if state.is_fault else "✅",
                state.replaced_page if state.replaced_page else "-"
            ]
            
            if algorithm_name == "BIT":
                values.append(str(state.bit_position) if state.bit_position is not None else "-")
            
            # Usar etiquetas para resaltar fallos
            tag = "fault" if state.is_fault else "normal"
            tree.insert("", tk.END, values=values, tags=(tag,))
        
        # Configurar colores para las etiquetas
        tree.tag_configure("fault", background="#ffcccc")
        tree.tag_configure("normal", background="white")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tab, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar tabla y scrollbar
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
    
    def export_results(self, fifo_history, opt_history, bit_history):
        """Exporta los resultados a un archivo CSV"""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Guardar resultados"
        )
        
        if not file_path:
            return
            
        try:
            with open(file_path, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                
                # Encabezados
                writer.writerow(["Algoritmo", "Paso", "Página", "Cola", "Fallo", "Reemplazada", "Bit en"])
                
                # Datos FIFO
                for i, state in enumerate(fifo_history, 1):
                    writer.writerow([
                        "FIFO", i, state.current_page, 
                        ", ".join(state.queue), 
                        "Sí" if state.is_fault else "No",
                        state.replaced_page if state.replaced_page else "-",
                        "-"
                    ])
                
                # Datos OPT
                for i, state in enumerate(opt_history, 1):
                    writer.writerow([
                        "OPT", i, state.current_page, 
                        ", ".join(state.queue), 
                        "Sí" if state.is_fault else "No",
                        state.replaced_page if state.replaced_page else "-",
                        "-"
                    ])
                
                # Datos BIT
                for i, state in enumerate(bit_history, 1):
                    writer.writerow([
                        "BIT", i, state.current_page, 
                        ", ".join(state.queue), 
                        "Sí" if state.is_fault else "No",
                        state.replaced_page if state.replaced_page else "-",
                        state.bit_position if state.bit_position is not None else "-"
                    ])
                    
            messagebox.showinfo("Éxito", f"Resultados exportados correctamente a {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar resultados: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PageReplacementGUI(root)
    root.mainloop()
import sys
import os
# Agregar el directorio raíz del proyecto al PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter
from tkinter import ttk, Menu, Toplevel, Label, messagebox, StringVar
from tkinter.filedialog import askopenfilename, asksaveasfile, askopenfile
from src.txt_process import txt_to_csv_celda, txt_to_csv_jump, txt_to_csv_cic
from src.csv_process import process_csv_celda, process_csv_jump, process_csv_run, process_csv_cic
import re
from reportlab.pdfgen import canvas

# Aquí deberías importar tus funciones de procesamiento:
# from procesamiento import txt_to_csv_celda, txt_to_csv_jump, txt_to_csv_cic, process_csv_celda, process_csv_jump

class Window(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self._config_window()
        self._init_vars()
        self._init_styles()
        self._init_layout()

    def _config_window(self):
        self.title('Laboratorio de Rendimiento Humano - CAU - PDF Generator')
        self.iconbitmap(r'c:\Users\gerog\source\lrh_cau_inform\front\caulab.ico')
        self.geometry("1100x900+100+0")
        self.deiconify()

    def _init_vars(self):
        # Archivos base
        self.arch = None
        self.open_arch = False

        # Variables de archivos CSV (Celda, Jump, Run, Cic)
        for name in ['cuadd', 'cuadi', 'isqd', 'isqi']:
            setattr(self, f'celda{name}', f'celda{name}.csv')
            setattr(self, f'celda{name}2', f'celda{name}2.csv')
            setattr(self, f'celda{name}3', f'celda{name}3.csv')

        self.cmja = 'cmja.csv'
        self.cmj = 'cmj.csv'
        self.sj = 'sj.csv'
        self.rj_opt = 'rj_opt.csv'
        self.run1 = 'run1.csv'
        self.run2 = 'run2.csv'
        self.run3 = 'run3.csv'
        self.cic1 = 'cic1.csv'
        self.cic2 = 'cic2.csv'
        self.cic3 = 'cic3.csv'

        # Verificación de carga
        self.verifications = {
            'celda': [0, 0, 0, 0],
            'jump': [0, 0, 0, 0]
        }

    def _init_styles(self):
        ttk.Style().configure(
            'Success.TButton', foreground='black', background='green',
            font=('Arial', 10, 'bold'), width=20
        )

    def _init_layout(self):
        self._config_grid()
        self.menu()
        self._widgets()

    # --- Layout Grid ---
    def _config_grid(self):
        for i in range(10):
            self.rowconfigure(i, weight=10)
        for j in range(9):
            self.columnconfigure(j, weight=10)
        self.rowconfigure(9, weight=5, minsize=10)

    # --- Menú ---
    def menu(self):
        menu_ppal = Menu(self)

        submenu_arch = Menu(menu_ppal, tearoff=False)
        submenu_open = Menu(submenu_arch, tearoff=False)
        submenu_open.add_command(label='.csv', command=self._opencsv)
        submenu_open.add_command(label='.txt', command=self._opentxt)
        submenu_arch.add_cascade(menu=submenu_open, label='Abrir')
        submenu_arch.add_command(label='Guardar', command=self._save)

        submenu_saveas = Menu(submenu_arch, tearoff=False)
        submenu_saveas.add_command(label='.pdf', command=self._saveaspdf)
        submenu_saveas.add_command(label='.txt')
        submenu_arch.add_cascade(menu=submenu_saveas, label='Guardar Como')
        submenu_arch.add_separator()
        submenu_arch.add_command(label='Cerrar', command=self.exit_w)

        submenu_help = Menu(menu_ppal, tearoff=0)
        submenu_help.add_command(label='Acerca de', command=self._help)

        menu_ppal.add_cascade(menu=submenu_arch, label='Archivo')
        menu_ppal.add_cascade(menu=submenu_help, label='Ayuda')

        self.config(menu=menu_ppal)

    # --- Funciones de Archivo y PDF ---
    def _save(self):
        if self.open_arch:
            with open(self.open_arch.name, 'w') as self.arch:
                txt = self.txt.get(1.0, tkinter.END)
                self.arch.write(txt)
                self.title(f'Editor de Texto: {self.open_arch.name}')
                self._bar()
        else:
            self._saveastxt()

    def _saveastxt(self):
        try:
            self.arch = asksaveasfile(defaultextension='.txt', filetypes=[('Archivos de texto', '*.txt')])
            if not self.arch:
                return
            txt = self.txt.get(1.0, tkinter.END)
            self.arch.write(txt)
            self.title(f'Editor de Texto: {self.arch.name}')
            self.open_arch = self.arch
            self.arch.close()
            self._bar()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def _saveaspdf(self):
        try:
            self.arch = asksaveasfile(defaultextension='.pdf', filetypes=[('Archivos pdf', '*.pdf')])
            if not self.arch:
                return
            c = canvas.Canvas(self.arch.name)
            text = self.txt.get(1.0, tkinter.END)
            c.setFont("Times-Roman", 12)
            y = 800
            for line in text.splitlines():
                c.drawString(50, y, line)
                y -= 15
                if y < 40:
                    c.showPage()
                    c.setFont("Times-Roman", 12)
                    y = 800
            c.save()
            self._bar()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def _opencsv(self):
        pass  # Implementar si es necesario

    def _opentxt(self):
        try:
            self.open_arch = askopenfile(defaultextension='.txt', filetypes=[('Archivos de texto', '*.txt')], mode='r+')
            if not self.open_arch:
                return
            self.coments1.delete(1.0, tkinter.END)
            txt = self.open_arch.read()
            self.coments1.insert(1.0, txt)
            self.title(f'*Editor de Texto: {self.open_arch.name}')
            self.open_arch.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def exit_w(self):
        self.quit()
        self.destroy()
        sys.exit()

    def _help(self):
        help_window = Toplevel(self)
        help_window.title("Ayuda")
        help_window.geometry("300x200")
        label = Label(help_window, text="Este es el texto de ayuda.\nAquí se explica cómo usar la app.")
        label.grid(sticky='NSEW', pady=1, padx=1)
        close_button = ttk.Button(help_window, text="Cerrar", command=help_window.destroy)
        close_button.grid(sticky='NSEW', pady=1, padx=1)

    def _bar(self):
        pass  # Para ser implementado si se necesita una barra de progreso

if __name__ == '__main__':
    window = Window()
    window.mainloop()

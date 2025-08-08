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

class Window(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self._setup_window()
        self._initialize_variables()
        self._config_grid()
        self._create_widgets()
        self._setup_styles()

    def _setup_window(self):
        """Configura la ventana principal"""
        self.title('Laboratorio de Rendimiento Humano - CAU - PDF Generator')
        self.iconbitmap(r'c:\Users\gerog\source\lrh_cau_inform\front\caulab.ico')
        self.geometry("1100x850+100+0")
        self.deiconify()

    def _initialize_variables(self):
        """Inicializa las variables de instancia"""
        # Variables para archivos
        self.file_vars = {
            'celda': {
                'initial': ['celdacuadd.csv', 'celdacuadi.csv', 'celdaisqd.csv', 'celdaisqi.csv'],
                'reev1': ['celdacuadd2.csv', 'celdacuadi2.csv', 'celdaisqd2.csv', 'celdaisqi2.csv'],
                'reev2': ['celdacuadd3.csv', 'celdacuadi3.csv', 'celdaisqd3.csv', 'celdaisqi3.csv']
            },
            'jump': {
                'initial': ['cmja.csv', 'cmj.csv', 'sj.csv', 'rj_opt.csv'],
                'reev1': ['cmja2.csv', 'cmj2.csv', 'sj2.csv', 'rj_opt2.csv'],
                'reev2': ['cmja3.csv', 'cmj3.csv', 'sj3.csv', 'rj_opt3.csv']
            },
            'run': ['run1.csv', 'run2.csv', 'run3.csv'],
            'cic': ['cic1.csv', 'cic2.csv', 'cic3.csv']
        }
        
        # Variables de verificación
        self.verification_flags = {
            'celda': [0, 0, 0, 0],
            'jump': [0, 0, 0, 0]
        }
        
        # Variables de texto
        self.pct_name_var = StringVar(value='Nombre y Apellido')
        self.pct_date_var = StringVar(value='YYYY-MM-DD')
        
        # Variables de movilidad
        self.mov_vars = {
            'mov1': StringVar(value='Cadera'),
            'mov2': StringVar(value='Cadera'),
            'mov3': StringVar(value='Cadera'),
            'mov4': StringVar(value='Cadera'),
            'mov5': StringVar(value='Tobillo'),
            'mov6': StringVar(value='Tobillo'),
            'mov7': StringVar(value='Psoas'),
            'mov8': StringVar(value='Psoas')
        }
        
        # Variables de MC Gill
        self.mcg_vars = {
            'mcg1': StringVar(value='Frente'),
            'mcg2': StringVar(value='Trasero'),
            'mcg3': StringVar(value='Lat I'),
            'mcg4': StringVar(value='Lat D')
        }

    def _config_grid(self):
        """Configura el grid de la ventana"""
        for i in range(9):
            self.rowconfigure(i, weight=10)
        self.rowconfigure(9, weight=5, minsize=10)
        
        for i in range(9):
            self.columnconfigure(i, weight=10)

    def _setup_styles(self):
        """Configura los estilos de los widgets"""
        ttk.Style().configure('Success.TButton', 
                            foreground='black', 
                            background='green', 
                            font=('Arial', 10, 'bold'), 
                            width=20)

    def _create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        self._create_menu()
        self._create_patient_info_widgets()
        self._create_mobility_widgets()
        self._create_cell_widgets()
        self._create_mcgill_widgets()
        self._create_jump_widgets()
        self._create_run_widgets()
        self._create_cycling_widgets()
        #self._create_kine_widgets()
        self._create_reevaluation_widgets()
        self._create_pdf_button()

    def _create_menu(self):
        """Crea el menú principal"""
        menu_ppal = Menu(self)
        
        # Submenú Archivo
        submenu_arch = Menu(menu_ppal, tearoff=False)
        submenu_open = Menu(submenu_arch, tearoff=False)
        submenu_open.add_command(label='.csv', command=self._opencsv)
        submenu_open.add_command(label='.txt', command=self._opentxt)
        submenu_arch.add_cascade(menu=submenu_open, label='Abrir')
        submenu_arch.add_command(label='Guardar', command=self._save)
        
        submenu_saveas = Menu(submenu_arch, tearoff=False)
        submenu_saveas.add_command(label='.pdf', command=self._saveaspdf)
        submenu_saveas.add_command(label='.txt', command=self._saveastxt)
        submenu_arch.add_cascade(menu=submenu_saveas, label='Guardar Como')
        submenu_arch.add_separator()
        submenu_arch.add_command(label='Cerrar', command=self.exit_w)
        
        # Submenú Ayuda
        submenu_arch2 = Menu(menu_ppal, tearoff=0)
        submenu_arch2.add_command(label='Acerca de', command=self._help)
        
        # Añadir menús principales
        menu_ppal.add_cascade(menu=submenu_arch, label='Archivo')
        menu_ppal.add_cascade(menu=submenu_arch2, label='Ayuda')
        self.config(menu=menu_ppal)

    def _create_patient_info_widgets(self):
        """Crea widgets para información del paciente"""
        # Función para limpiar entrada
        def clean_entry(entry_var):
            entry_var.set('')

        # Validación de fecha
        def validate_date_format(*args):
            date_value = self.pct_date_var.get()
            if len(date_value) != 10 or not re.match(r'^\d{4}-\d{2}-\d{2}$', date_value):
                self.pct_date_var.set('YYYY-MM-DD')

        # Validación de nombre
        def validate_not_empty_name(*args):
            if not self.pct_name_var.get().strip():
                self.pct_name_var.set('Nombre y Apellido')

        # Entrada de nombre
        self.pct_name = ttk.Entry(self, textvariable=self.pct_name_var)
        self.pct_name.grid(row=1, rowspan=1, column=6, sticky='EW', padx=5, pady=5)
        self.pct_name.bind('<FocusIn>', lambda e: clean_entry(self.pct_name_var))
        self.pct_name.bind('<FocusOut>', validate_not_empty_name)

        # Entrada de fecha
        self.pct_date = ttk.Entry(self, textvariable=self.pct_date_var)
        self.pct_date.grid(row=1, rowspan=1, column=7, sticky='EW', padx=5, pady=5)
        self.pct_date.bind('<FocusIn>', lambda e: clean_entry(self.pct_date_var))
        self.pct_date.bind('<FocusOut>', validate_date_format)

    def _create_mobility_widgets(self):
        """Crea widgets para movilidad"""
        label_mov = ttk.Label(self, text="Movilidad:")
        label_mov.grid(row=0, column=0, sticky='EW', padx=5, pady=5)

        for i, (key, var) in enumerate(self.mov_vars.items(), start=1):
            entry = ttk.Entry(self, textvariable=var)
            entry.grid(row=0, column=i, sticky='EW', padx=5, pady=5)
            entry.bind('<FocusIn>', lambda e, v=var: v.set(''))

    def _create_cell_widgets(self):
        """Crea widgets para pruebas de celda"""
        label_celda = ttk.Label(self, text="Celda:")
        label_celda.grid(row=1, column=0, sticky='EW', padx=5, pady=5)

        # Botones para pruebas iniciales
        texts = ['CUAD D', 'CUAD I', 'ISQ D', 'ISQ I']
        self.cell_buttons = []
        
        for i, text in enumerate(texts, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['celda']['initial'][idx-1], 
                    f'btn_celda{idx}', 
                    'celda',
                    idx-1
                )
            )
            btn.grid(row=1, column=i, sticky='NSEW', pady=1, padx=1)
            self.cell_buttons.append(btn)
            setattr(self, f'btn_celda{i}', btn)

    def _create_mcgill_widgets(self):
        """Crea widgets para pruebas de MC Gill"""
        label_mcgill = ttk.Label(self, text="MC Gill:")
        label_mcgill.grid(row=3, column=0, sticky='EW', padx=5, pady=5)

        for i, (key, var) in enumerate(self.mcg_vars.items(), start=1):
            entry = ttk.Entry(self, textvariable=var)
            entry.grid(row=3, column=i, sticky='EW', padx=5, pady=5)
            entry.bind('<FocusIn>', lambda e, v=var: v.set(''))

    def _create_jump_widgets(self):
        """Crea widgets para pruebas de salto"""
        label_saltos = ttk.Label(self, text="Saltos:")
        label_saltos.grid(row=5, column=0, sticky='EW', padx=5, pady=5)

        # Botones para pruebas de salto
        texts = ['CMJ A', 'CMJ', 'SJ', 'RJ[opc]']
        self.jump_buttons = []
        
        for i, text in enumerate(texts, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['jump'][idx-1], 
                    f'btn_jump{idx}', 
                    'jump',
                    idx-1
                )
            )
            btn.grid(row=5, column=i, sticky='NSEW', pady=1, padx=1)
            self.jump_buttons.append(btn)
            setattr(self, f'btn_jump{i}', btn)

    def _create_run_widgets(self):
        """Crea widgets para pruebas de running"""
        label_run = ttk.Label(self, text="Running:")
        label_run.grid(row=7, column=0, sticky='EW', padx=5, pady=5)

        for i in range(1, 4):
            btn = ttk.Button(
                self, 
                text=f'Vel {i}', 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['run'][idx-1], 
                    f'btn_run{idx}', 
                    'run'
                )
            )
            btn.grid(row=7, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f'btn_run{i}', btn)

    def _create_cycling_widgets(self):
        """Crea widgets para pruebas de ciclismo"""
        label_cic = ttk.Label(self, text="Ciclismo:")
        label_cic.grid(row=9, column=0, sticky='EW', padx=5, pady=5)

        for i in range(1, 4):
            btn = ttk.Button(
                self, 
                text=f'Vel {i}', 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['cic'][idx-1], 
                    f'btn_cic{idx}', 
                    'cic'
                )
            )
            btn.grid(row=9, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f'btn_cic{i}', btn)

    # def _create_kine_widgets(self):
    #     """Crea widgets para observaciones de kinesiología"""
    #     label_kine = ttk.Label(self, text="KINE:")
    #     label_kine.grid(row=6, column=0, sticky='EW', padx=5, pady=5)
        
    #     btn_kin = ttk.Button(self, text='OBS', command=self.popkine)
    #     btn_kin.grid(row=6, column=1, columnspan=4, sticky='NSEW', pady=1, padx=1)

    def _create_reevaluation_widgets(self):
        rev_row = 2
        """Crea widgets para reevaluaciones"""
        label_celda = ttk.Label(self, text="Celda REs:")
        label_celda.grid(row=rev_row, column=0, sticky='EW', padx=5, pady=5)

        label_saltos = ttk.Label(self, text="Saltos REs:")
        label_saltos.grid(row=rev_row + 4, column=0, sticky='EW', padx=5, pady=5)

        label_saltos = ttk.Label(self, text="McGill REs:")
        label_saltos.grid(row=rev_row + 2, column=0, sticky='EW', padx=5, pady=5)

        # Reevaluación 1
        texts_reev1_cell = ['CUAD D 2.0', 'CUAD I 2.0', 'ISQ D 2.0', 'ISQ I 2.0']
        texts_reev1_jump = ['CMJA 2.0', 'CMJ 2.0', 'SJ 2.0', 'RJ 2.0']
        for i, text in enumerate(texts_reev1_cell, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['celda']['reev1'][idx-1], 
                    f're_ev_celda{idx}', 
                    'celda'
                )
            )
            btn.grid(row=rev_row, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f're_ev_celda{i}', btn)
        for i, text in enumerate(texts_reev1_jump, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['jump']['reev1'][idx-1], 
                    f're_ev_jump{idx}', 
                    'jump'
                )
            )
            btn.grid(row=rev_row + 4, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f're_ev_jump{i}', btn)

        # Reevaluación 2
        texts_reev2_cell = ['CUAD D 3.0', 'CUAD I 3.0', 'ISQ D 3.0', 'ISQ I 3.0']
        texts_reev2_jump = ['CMJA 3.0', 'CMJ 3.0', 'SJ 3.0', 'RJ 3.0']
        for i, text in enumerate(texts_reev2_cell, start=5):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['celda']['reev2'][idx-5], 
                    f're_ev2_celda{idx-4}', 
                    'celda'
                )
            )
            btn.grid(row=rev_row, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f're_ev2_celda{i-4}', btn)
        for i, text in enumerate(texts_reev2_jump, start=5):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['jump']['reev2'][idx-5], 
                    f're_ev2_jump{idx-4}', 
                    'jump'
                )
            )
            btn.grid(row=rev_row + 4, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f're_ev2_jump{i-4}', btn)

        # Opción para marcar como reevaluación
        self.reevaluation_var = tkinter.IntVar()
        self.reevaluation_check = ttk.Checkbutton(
            self, 
            text="Re-Evaluación 1", 
            variable=self.reevaluation_var
        )
        self.reevaluation_check.grid(row=10, column=1, columnspan=3, sticky='EW')

        # Opción para marcar como segunda reevaluación
        self.reevaluation_var2 = tkinter.IntVar()
        self.reevaluation_check2 = ttk.Checkbutton(
            self, 
            text="Re-Evaluación 2", 
            variable=self.reevaluation_var2
        )
        self.reevaluation_check2.grid(row=10, column=5, columnspan=3, sticky='EW')

    def _create_pdf_button(self):
        """Crea el botón para generar PDF"""
        self.btn_save = ttk.Button(self, text='GENERAR PDF', command=self._gen_pdf)
        self.btn_save.grid(row=11, column=0, columnspan=8, sticky='NSEW', pady=1, padx=1)

    def _conv_txt_to_csv(self, csv_arch, button_name: str, test_type: str, index=None):
        """Convierte archivos de texto a CSV y actualiza la interfaz"""
        button = getattr(self, button_name)
        
        arch = askopenfilename(
            defaultextension='.txt',
            filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')]
        )
        
        if not arch:
            return
        
        try:
            if test_type == 'celda':
                csv_arch = txt_to_csv_celda(arch, csv_arch)
                if index is not None:
                    self.verification_flags['celda'][index] = 1
                    setattr(self, f'celda{"cuad" if index < 2 else "isq"}{"d" if index % 2 == 0 else "i"}', csv_arch)

            elif test_type == 'jump':
                csv_arch = txt_to_csv_jump(arch, csv_arch)
                if index is not None:
                    self.verification_flags['jump'][index] = 1
                    setattr(self, ['cmja', 'cmj', 'sj', 'rj_opt'][index], csv_arch)

            elif test_type == 'run':
                csv_arch = txt_to_csv_cic(arch, csv_arch)

            elif test_type == 'cic':
                csv_arch = txt_to_csv_cic(arch, csv_arch)
            
            print(f"Archivo convertido exitosamente: {csv_arch}")
            button.config(style='Success.TButton', text=os.path.basename(arch))
        
        except UnicodeDecodeError as e:
            print(f"Error al leer el archivo: {e}")
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")
        except Exception as e:
            print(f"Error al convertir el archivo: {e}")
            messagebox.showerror("Error", f"Error al convertir el archivo:\n{e}")

    def _gen_pdf(self):
        """Genera el PDF con los datos recopilados"""
        # Verificar datos de celda
        if all(self.verification_flags['celda']):
            for path in [self.celdacuadd, self.celdacuadi, self.celdaisqd, self.celdaisqi]:
                if not os.path.exists(path) or os.path.getsize(path) == 0:
                    raise ValueError(f"El archivo {path} no existe o está vacío")
            
            process_csv_celda(
                name=self.pct_name_var.get(), 
                data_cuadd=self.celdacuadd, 
                data_cuadi=self.celdacuadi, 
                data_isqd=self.celdaisqd, 
                data_isqi=self.celdaisqi, 
                date_test=self.pct_date_var.get(), 
                window=self,
                is_reevaluation=bool(self.reevaluation_var.get())
            )
        
        # Verificar datos de saltos
        if all(self.verification_flags['jump']):
            process_csv_jump(
                name=self.pct_name_var.get(), 
                data_cmj=self.cmj, 
                data_cmja=self.cmja, 
                data_sj=self.sj, 
                data_rj_opt=self.rj_opt, 
                date_test=self.pct_date_var.get(), 
                window=self, 
                tipo='jump', 
                mode=1,
                is_reevaluation=bool(self.reevaluation_var.get())
            )

    def popkine(self):
        """Muestra ventana de observaciones de kinesiología"""
        pop = Toplevel(self)
        pop.title("KINE - Observaciones")
        pop.geometry("500x500")
        
        for i in range(2):
            pop.rowconfigure(i, weight=1)
            pop.columnconfigure(i, weight=1)
        
        pop.resizable(True, False)
        pop.iconbitmap('C:\\Users\\gerog\\source\\lrh_cau_inform\\front\\bell.ico')

        lab = Label(pop, text="No va a haber un label, tengo que ver que va a ir")
        lab.grid(pady=10, row=0, column=0, columnspan=2, sticky='NSWE')

    def _help(self):
        """Muestra ventana de ayuda"""
        help_window = Toplevel(self)
        help_window.title("Ayuda")
        help_window.geometry("300x200")

        label = Label(help_window, text="Este es el texto de ayuda.\nAquí se explica cómo usar la app.")
        label.grid(sticky='NSEW', pady=1, padx=1)

        close_button = ttk.Button(help_window, text="Cerrar", command=help_window.destroy)
        close_button.grid(sticky='NSEW', pady=1, padx=1)

    def exit_w(self):
        """Cierra la aplicación"""
        self.quit()
        self.destroy()
        sys.exit()

    # Métodos para manejo de archivos (simplificados)
    def _saveastxt(self):
        try:
            self.arch = asksaveasfile(
                defaultextension='.txt',
                filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')]
            )
            if not self.arch:
                return
            # Aquí iría la lógica para guardar el archivo
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def _saveaspdf(self):
        try:
            self.arch = asksaveasfile(
                defaultextension='.pdf',
                filetypes=[('Archivos pdf', '*.pdf'), ('Todos los archivos', '*.*')]
            )
            if not self.arch:
                return
            # Aquí iría la lógica para guardar el PDF
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def _save(self):
        if hasattr(self, 'open_arch') and self.open_arch:
            # Lógica para guardar el archivo abierto
            pass
        else:
            self._saveastxt()

    def _opencsv(self):
        pass  # Implementar según necesidades

    def _opentxt(self):
        try:
            self.open_arch = askopenfile(
                defaultextension='.txt',
                filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')],
                mode='r+'
            )
            if not self.open_arch:
                return
            # Aquí iría la lógica para abrir el archivo
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

if __name__ == '__main__':
    window = Window()
    window.mainloop()
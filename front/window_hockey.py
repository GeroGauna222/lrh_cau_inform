import sys
import os
# Agregar el directorio raíz del proyecto al PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter
from tkinter import ttk, Menu, Toplevel, Label, messagebox, StringVar
from tkinter.filedialog import askopenfilename, asksaveasfile, askopenfile
from src.txt_process import txt_to_csv_celda, txt_to_csv_jump, txt_to_csv_cic, dat_to_csv_celda
from src.csv_process import process_csv_celda, process_csv_celda_rev, process_csv_run
from src.str_process import process_movility, process_mcgill, process_mcgill_rev1, process_mcgill_rev2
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
        self.geometry("1200x300+130+130")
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
            'run': {
                'initial': ['run1.csv', 'run2.csv', 'run3.csv'],
                'reev1': ['run12.csv', 'run22.csv', 'run32.csv'],
                'reev2': ['run13.csv', 'run23.csv', 'run33.csv']
            }
        }
        
        # Variables de verificación
        self.verification_flags = {
            'celda': {
                'initial': [0,0,0,0],
                'reev1': [0,0,0,0],
                'reev2': [0,0,0,0]
            },
            'run': {
                'initial': [0,0,0,0],
                'reev1': [0,0,0,0],
                'reev2': [0,0,0,0]
            },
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
        # Variables de MC Gill RE1
        self.mcg_vars2 = {
            'mcg12': StringVar(value='Frente 2.0'),
            'mcg22': StringVar(value='Trasero 2.0'),
            'mcg32': StringVar(value='Lat I 2.0'),
            'mcg42': StringVar(value='Lat D 2.0')
        }
        # Variables de MC Gill RE2
        self.mcg_vars3 = {
            'mcg13': StringVar(value='Frente 3.0'),
            'mcg23': StringVar(value='Trasero 3.0'),
            'mcg33': StringVar(value='Lat I 3.0'),
            'mcg43': StringVar(value='Lat D 3.0')
        }

    def _config_grid(self):
        """Configura el grid de la ventana"""
        for i in range(6):
            self.rowconfigure(i, weight=10, minsize=10)
        
        for i in range(10):
            self.columnconfigure(i, weight=10)

    def _setup_styles(self):
        """Configura los estilos de los widgets"""
        ttk.Style().configure('Success.TButton', 
                            foreground='black', 
                            background='green', 
                            font=('Arial', 10, 'bold'), 
                            width=20)
        ttk.Style().configure('Fail.TButton', 
                            foreground='black', 
                            background='red', 
                            font=('Arial', 10, 'bold'), 
                            width=20)
        ttk.Style().configure('Primary.TButton', 
                            foreground='black', 
                            background='#1e90ff', 
                            font=('Arial', 10, 'bold'), 
                            width=20)
        ttk.Style().configure('Reset.TButton', 
                            foreground='black', 
                            background='#0e9096', 
                            font=('Arial', 10, 'bold'), 
                            width=20)
        ttk.Style().configure('Status.TLabel', 
                            foreground='black', 
                            background='#c1f2f5', 
                            anchor='center', 
                            justify='center',
                            relief='sunken',
                            font=('Arial', 10, 'bold'), 
                            width=20)
        ttk.Style().configure('Basic.TButton',  
                            font=('Arial', 10), 
                            width=20)

    def _create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        self._create_menu()
        self._create_status_bar()
        self._create_patient_info_widgets()
        self._create_mobility_widgets()
        self._create_cell_widgets()
        self._create_mcgill_widgets()
        self._create_run_widgets()
        self._create_reevaluation_widgets()
        self._create_pdf_button()
        self._create_reset_button()

    def _create_status_bar(self):
        """Crea una barra de estado en la parte inferior de la ventana"""
        self.status_var = StringVar()
        self.status_var.set("Listo")
        self.status_bar = ttk.Label(self, textvariable=self.status_var, relief='raised', anchor='center', justify='center', style='Status.TLabel')
        self.status_bar.grid(row=9, column=0, columnspan=4, sticky='EW')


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
        self.pct_name.grid(row=7, rowspan=1, column=7, sticky='EW', padx=5, pady=5)
        self.pct_name.bind('<FocusIn>', lambda e: clean_entry(self.pct_name_var))
        self.pct_name.bind('<FocusOut>', validate_not_empty_name)

        # Entrada de fecha
        self.pct_date = ttk.Entry(self, textvariable=self.pct_date_var)
        self.pct_date.grid(row=7, rowspan=1, column=8, sticky='EW', padx=5, pady=5)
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

    def _create_run_widgets(self):
        """Crea widgets para pruebas de running"""
        label_run = ttk.Label(self, text="Running:")
        label_run.grid(row=5, column=0, sticky='EW', padx=5, pady=5)

        for i in range(1, 4):
            btn = ttk.Button(
                self, 
                text=f'EV-{i}', 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['run'][idx-1], 
                    f'btn_run{idx}', 
                    'run'
                )
            )
            btn.grid(row=5, column=i, sticky='NSEW', pady=1, padx=1)
            setattr(self, f'btn_run{i}', btn)

    def _create_reevaluation_widgets(self):
        rev_row = 2
        """Crea widgets para reevaluaciones"""
        label_celda = ttk.Label(self, text="Celda REs:")
        label_celda.grid(row=rev_row, column=0, sticky='EW', padx=1, pady=1)

        label_mcg = ttk.Label(self, text="McGill REs:")
        label_mcg.grid(row=rev_row + 2, column=0, sticky='EW', padx=1, pady=1)

        label_run = ttk.Label(self, text="VEL REs:")
        label_run.grid(row=rev_row + 4, column=0, sticky='EW', padx=1, pady=1)

        # Reevaluación 1
        self.cell_rev1_buttons = []
        texts_reev1_cell = ['CUAD D 2.0', 'CUAD I 2.0', 'ISQ D 2.0', 'ISQ I 2.0']
        
        for i, text in enumerate(texts_reev1_cell, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['celda']['reev1'][idx-1], 
                    f're_ev_celda{idx}', 
                    'celda_rev1', idx-1
                )
            )
            btn.grid(row=rev_row, column=i, sticky='NSEW', pady=1, padx=1)
            self.cell_rev1_buttons.append(btn)
            setattr(self, f're_ev_celda{i}', btn)

        for i, (key, var) in enumerate(self.mcg_vars2.items(), start=1):
            entry2 = ttk.Entry(self, textvariable=var)
            entry2.grid(row=4, column=i, sticky='EW', padx=5, pady=5)
            entry2.bind('<FocusIn>', lambda e, v=var: v.set(''))

        self.run_rev1_buttons = []
        texts_reev1_run = ['EV-1 2.0', 'EV-2 2.0', 'EV-3 2.0']
        
        for i, text in enumerate(texts_reev1_run, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['run']['reev1'][idx-1], 
                    f're_ev_run{idx}', 
                    'run_rev1', idx-1
                )
            )
            btn.grid(row=6, column=i, sticky='NSEW', pady=1, padx=1)
            self.run_rev1_buttons.append(btn)
            setattr(self, f're_ev_run{i}', btn)

        # Reevaluación 2
        self.cell_rev2_buttons = []
        texts_reev2_cell = ['CUAD D 3.0', 'CUAD I 3.0', 'ISQ D 3.0', 'ISQ I 3.0']
        for i, text in enumerate(texts_reev2_cell, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['celda']['reev2'][idx-1], 
                    f're_ev2_celda{idx}', 
                    'celda_rev2', idx-1
                )
            )
            btn.grid(row=rev_row, column=i+4, sticky='NSEW', pady=1, padx=1)
            self.cell_rev2_buttons.append(btn)
            setattr(self, f're_ev2_celda{i}', btn)

        # Reevaluación 2
        self.run_rev2_buttons = []
        texts_reev2_run = ['EV-1 3.0', 'EV-2 3.0', 'EV-3 3.0']
        for i, text in enumerate(texts_reev2_run, start=1):
            btn = ttk.Button(
                self, 
                text=text, 
                command=lambda idx=i: self._conv_txt_to_csv(
                    self.file_vars['run']['reev2'][idx-1], 
                    f're_ev2_run{idx}', 
                    'run_rev2', idx-1
                )
            )
            btn.grid(row=6, column=i+4, sticky='NSEW', pady=1, padx=1)
            self.run_rev2_buttons.append(btn)
            setattr(self, f're_ev2_run{i}', btn)

        for i, (key, var) in enumerate(self.mcg_vars3.items(), start=1):
            entry3 = ttk.Entry(self, textvariable=var)
            entry3.grid(row=4, column=i+4, sticky='EW', padx=5, pady=5)
            entry3.bind('<FocusIn>', lambda e, v=var: v.set(''))

        # Opción para marcar como reevaluación
        self.reevaluation_var = tkinter.IntVar()
        self.reevaluation_check = ttk.Checkbutton(
            self, 
            text="Re-Evaluación 1", 
            variable=self.reevaluation_var, 
            state='disabled'
        )
        self.reevaluation_check.grid(row=7, column=1, columnspan=3, sticky='EW')

        # Opción para marcar como segunda reevaluación
        self.reevaluation_var2 = tkinter.IntVar()
        self.reevaluation_check2 = ttk.Checkbutton(
            self, 
            text="Re-Evaluación 2", 
            variable=self.reevaluation_var2, 
            state='disabled'
        )
        self.reevaluation_check2.grid(row=7, column=5, columnspan=2, sticky='EW')


    def _create_pdf_button(self):
        """Crea el botón para generar PDF"""
        self.btn_save = ttk.Button(self, text='GENERAR PDF', command=self._gen_pdf)
        self.btn_save.grid(row=8, column=0, columnspan=9, sticky='NSEW', pady=1, padx=1)

    def _create_reset_button(self):
        """Crea el botón para reiniciar la aplicación"""

        self.btn_reset = ttk.Button(self, text='REINICIAR', command=self._reset_app, style='Reset.TButton')
        self.btn_reset.grid(row=9, column=5, columnspan=4, sticky='NSEW', pady=1, padx=1)

    def _conv_txt_to_csv(self, csv_arch, button_name: str, test_type: str, index=None):
        """Convierte archivos de texto a CSV y actualiza la interfaz"""
        button = getattr(self, button_name)
        arch = askopenfilename(
            defaultextension='.txt',
            filetypes=[('Archivos de texto', '*.txt'), ('Archivos de datos', '*.dat'), ('Todos los archivos', '*.*')]
        )
        
        if not arch:
            return
        
        try:
            reev1 = self.file_vars['celda']['reev1']
            reev2 = self.file_vars['celda']['reev2']
            btn_name = os.path.basename(csv_arch)
            if test_type == 'celda':
                if 'txt' == arch.split(sep='.')[1]:
                    csv_arch = txt_to_csv_celda(arch, csv_arch)
                elif 'dat' == arch.split(sep='.')[1]:
                    csv_arch = dat_to_csv_celda(arch, csv_arch)
                if index is not None:
                    self.verification_flags['celda']['initial'][index] = 1
                    setattr(self, f'celda{"cuad" if index < 2 else "isq"}{"d" if index % 2 == 0 else "i"}', csv_arch)

            elif test_type == 'celda_rev1':
                if 'txt' == arch.split(sep='.')[1]:
                    csv_arch = txt_to_csv_celda(arch, csv_arch)
                elif 'dat' == arch.split(sep='.')[1]:
                    csv_arch = dat_to_csv_celda(arch, csv_arch)
                if index is not None:
                    self.verification_flags['celda']['reev1'][index] = 1
                    setattr(self, f're_ev_celda{"cuad" if index < 2 else "isq"}{"d" if index % 2 == 0 else "i"}', csv_arch)

                if btn_name in reev1:
                    idx = reev1.index(btn_name)
                    self.verification_flags['celda']['reev1'][idx] = 1
                    for i, k in enumerate(reev1):
                        flag = k in os.path.basename(getattr(self, f'celda{"cuad" if i < 2 else "isq"}{"d" if i % 2 == 0 else "i"}', csv_arch))
                    if flag:
                        self.reevaluation_var.set(1)
                    
            elif test_type == 'celda_rev2':
                if 'txt' == arch.split(sep='.')[1]:
                    csv_arch = txt_to_csv_celda(arch, csv_arch)
                elif 'dat' == arch.split(sep='.')[1]:
                    csv_arch = dat_to_csv_celda(arch, csv_arch)
                if index is not None:
                    self.verification_flags['celda']['reev2'][index] = 1
                    setattr(self, f're_ev2_celda{"cuad" if index < 2 else "isq"}{"d" if index % 2 == 0 else "i"}', csv_arch)

                if btn_name in reev2:
                    idx = reev2.index(btn_name)
                    self.verification_flags['celda']['reev2'][idx] = 1
                    for i, k in enumerate(reev1):
                        flag = k in os.path.basename(getattr(self, f'celda{"cuad" if i < 2 else "isq"}{"d" if i % 2 == 0 else "i"}', csv_arch))
                    if flag:
                        self.reevaluation_var.set(1)
                        self.reevaluation_var2.set(1)

            elif test_type == 'jump':
                csv_arch = txt_to_csv_jump(arch, csv_arch)
                if index is not None:
                    self.verification_flags['jump'][index] = 1
                    setattr(self, ['cmja', 'cmj', 'sj', 'rj_opt'][index], csv_arch)

            elif test_type == 'run':
                csv_arch = txt_to_csv_cic(arch, csv_arch)

            elif test_type == 'cic':
                csv_arch = txt_to_csv_cic(arch, csv_arch)

            if csv_arch is None:
                self.status_var.set("ERROR: No se pudo leer el archivo")
                button.config(style='Fail.TButton', text='Error de lectura')
            else:
                print(f"Archivo convertido exitosamente: {csv_arch}")
                button.config(style='Success.TButton', text=os.path.basename(arch))
                self.status_var.set(f"Archivo convertido exitosamente: {csv_arch}")
        
        except UnicodeDecodeError as e:
            print(f"Error al leer el archivo: {e}")
            self.status_var.set("ERROR: No se pudo leer el archivo")
            button.config(style='Fail.TButton', text='Error de lectura')
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")
        except Exception as e:
            print(f"Error al convertir el archivo: {e}")
            self.status_var.set("ERROR: No se pudo convertir el archivo")
            button.config(style='Fail.TButton', text='Error de conversión')
            messagebox.showerror("Error", f"Error al convertir el archivo:\n{e}")

    def _gen_pdf(self):
        """Genera el PDF con los datos recopilados"""

        if not self.pct_name_var.get().strip() or self.pct_name_var.get() == "Nombre y Apellido":
            messagebox.showwarning("Falta nombre", "Por favor, ingresá el nombre del paciente.")
            return

        if not re.match(r'^\d{4}-\d{2}-\d{2}$', self.pct_date_var.get()):
            messagebox.showwarning("Fecha inválida", "El formato de fecha debe ser YYYY-MM-DD.")
            return

        self.mov = [v.get() for k, v in self.mov_vars.items()]
        try:
            mov_vals = [float(m) for m in self.mov if m.strip() != '']
            if len(mov_vals) == 8:
                process_movility(
                    self, 
                    mov={"vals": mov_vals}, 
                    pct_name=self.pct_name_var.get(), 
                    pct_date=self.pct_date_var.get(), 
                    window=self
                )
        except ValueError:
            self.status_var.set("ERROR: Todos los campos de movilidad deben ser numéricos.")
        self.mcg = [v.get() for k, v in self.mcg_vars.items()]
        self.mcg2 = [v.get() for k, v in self.mcg_vars2.items()]
        self.mcg3 = [v.get() for k, v in self.mcg_vars3.items()]

        # Verificar datos de celda
        if all(all(self.verification_flags['celda'][etapa]) for etapa in ('initial', 'reev1', 'reev2')):
            
            for etapa in ['initial', 'reev1', 'reev2']:
                for i in range(4):
                    path = self.file_vars['celda'][etapa][i]
                    if not os.path.exists(path) or os.path.getsize(path) == 0:
                        raise ValueError(f"El archivo {path} no existe o está vacío")
            
            process_csv_celda_rev(
                name=self.pct_name_var.get(), 
                data_cuadd=[self.file_vars['celda']['initial'][0], self.file_vars['celda']['reev1'][0], self.file_vars['celda']['reev2'][0]], 
                data_cuadi=[self.file_vars['celda']['initial'][1], self.file_vars['celda']['reev1'][1], self.file_vars['celda']['reev2'][1]], 
                data_isqd=[self.file_vars['celda']['initial'][2], self.file_vars['celda']['reev1'][2], self.file_vars['celda']['reev2'][2]], 
                data_isqi=[self.file_vars['celda']['initial'][3], self.file_vars['celda']['reev1'][3], self.file_vars['celda']['reev2'][3]], 
                date_test=self.pct_date_var.get(), 
                window=self
                )
        elif all(self.verification_flags['celda']['initial']) and all(self.verification_flags['celda']['reev1']):
            for path in [self.celdacuadd, self.celdacuadi, self.celdaisqd, self.celdaisqi]:
                if not os.path.exists(path) or os.path.getsize(path) == 0:
                    raise ValueError(f"El archivo {path} no existe o está vacío")
            
            process_csv_celda_rev(
                name=self.pct_name_var.get(), 
                data_cuadd=[self.file_vars['celda']['initial'][0], self.file_vars['celda']['reev1'][0]], 
                data_cuadi=[self.file_vars['celda']['initial'][1], self.file_vars['celda']['reev1'][1]], 
                data_isqd=[self.file_vars['celda']['initial'][2], self.file_vars['celda']['reev1'][2]], 
                data_isqi=[self.file_vars['celda']['initial'][3], self.file_vars['celda']['reev1'][3]],  
                date_test=self.pct_date_var.get(), 
                window=self
                )
            
        elif all(self.verification_flags['celda']['initial']):
            for path in [self.celdacuadd, self.celdacuadi, self.celdaisqd, self.celdaisqi]:
                if not os.path.exists(path) or os.path.getsize(path) == 0:
                    raise ValueError(f"El archivo {path} no existe o está vacío")
            
            process_csv_celda(
                name=self.pct_name_var.get(), 
                data_cuadd=self.file_vars['celda']['initial'][0], 
                data_cuadi=self.file_vars['celda']['initial'][1], 
                data_isqd=self.file_vars['celda']['initial'][2], 
                data_isqi=self.file_vars['celda']['initial'][3], 
                date_test=self.pct_date_var.get(), 
                window=self
                )

        if all(m not in (None, '') for m in self.mcg3):
            process_mcgill_rev2(window=self, vals1=self.mcg, vals2=self.mcg2, vals3=self.mcg3, pct_date=self.pct_date_var.get(), pct_name=self.pct_name_var.get())
        elif all(m not in (None, '') for m in self.mcg2):
            process_mcgill_rev1(window=self, vals1=self.mcg, vals2=self.mcg2, pct_date=self.pct_date_var.get(), pct_name=self.pct_name_var.get())
        elif all(m not in (None, '') for m in self.mcg):
            process_mcgill(window=self, vals1=self.mcg, pct_date=self.pct_date_var.get(), pct_name=self.pct_name_var.get())

    def _reset_app(self):
        """Reinicia todos los campos a sus valores iniciales"""
        self._initialize_variables()
        texts = ['CUAD D', 'CUAD I', 'ISQ D', 'ISQ I']
        for i, btn in enumerate(self.cell_buttons):
            btn.config(style='Basic.TButton', text=texts[i])
        for i, btn in enumerate(self.cell_rev1_buttons):
            btn.config(style='Basic.TButton', text=f'{texts[i]} 2.0')
        for i, btn in enumerate(self.cell_rev2_buttons):
            btn.config(style='Basic.TButton', text=f'{texts[i]} 3.0')
        self.reevaluation_var.set(0)
        self.reevaluation_var2.set(0)
        self.status_var.set("Campos reiniciados.")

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
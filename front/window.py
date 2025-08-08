import sys
import os
# Agregar el directorio raíz del proyecto al PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter
from tkinter import ttk, messagebox, Menu, scrolledtext, Label, Toplevel
from tkinter.filedialog import askopenfile, askopenfilename, asksaveasfile
from tkinter import filedialog
from reportlab.pdfgen import canvas
from src.txt_process import txt_to_csv_celda, txt_to_csv_jump, txt_to_csv_cic
from src.csv_process import process_csv_celda, process_csv_jump, process_csv_run, process_csv_cic
import re


class Window(tkinter.Tk):
    def __init__(self):
        super().__init__()
        # base
        self.title('Laboratorio de Rendimiento Humano - CAU - PDF Generator')
        self.iconbitmap(r'c:\Users\gerog\source\lrh_cau_inform\front\caulab.ico')  # Update with the correct absolute path
        self.geometry("1100x900+100+0")
        self.deiconify()  # Muestra la ventana después de posicionarla
        # menu
        self.menu()
        # para grid
        self._config_grid()
        # para widgets
        self.arch = None
        self.open_arch = False
        self._widgets()
        self.celdacuadd = 'celdacuadd.csv'
        self.celdacuadi = 'celdacuadi.csv'
        self.celdaisqd = 'celdaisqd.csv'
        self.celdaisqi = 'celdaisqi.csv'
        self.celdacuadd2 = 'celdacuadd2.csv'
        self.celdacuadi2 = 'celdacuadi2.csv'
        self.celdaisqd2 = 'celdaisqd2.csv'
        self.celdaisqi2 = 'celdaisqi2.csv'
        self.celdacuadd3 = 'celdacuadd3.csv'
        self.celdacuadi3 = 'celdacuadi3.csv'
        self.celdaisqd3 = 'celdaisqd3.csv'
        self.celdaisqi3 = 'celdaisqi3.csv'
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
        self.c1_verif = 0
        self.c2_verif = 0
        self.c3_verif = 0
        self.c4_verif = 0
        self.jump1_verif = 0
        self.jump2_verif = 0
        self.jump3_verif = 0
        self.jump4_verif = 0
        ttk.Style().configure('Success.TButton', foreground='black', background='green', font=('Arial', 10, 'bold'), width=20)

    def _config_grid(self):
        self.rowconfigure(0, weight=10)
        self.rowconfigure(1, weight=10)
        self.columnconfigure(0, weight=10)
        self.columnconfigure(1, weight=10)
        self.columnconfigure(2, weight=10)
        self.columnconfigure(3, weight=10)
        self.columnconfigure(4, weight=10)
        self.columnconfigure(5, weight=10)
        self.columnconfigure(6, weight=10)
        self.columnconfigure(7, weight=10)
        self.columnconfigure(8, weight=10)
        self.rowconfigure(2, weight=10)
        self.rowconfigure(3, weight=30)
        self.rowconfigure(4, weight=10)
        self.rowconfigure(5, weight=10)
        self.rowconfigure(6, weight=10)
        self.rowconfigure(7, weight=30)
        self.rowconfigure(8, weight=30)
        self.rowconfigure(9, weight=5, minsize=10)


    def _conv_txt_to_csv(self, csv_arch, button: ttk.Button, type: str):

        arch = askopenfilename(
                defaultextension='.txt',
                filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')]
            )
        
        # Verifica si se seleccionó un archivo
        if not arch:
            return  # Si el usuario cancela, simplemente retorna
        
        try:
            if type == 'celda':
                csv_arch = txt_to_csv_celda(arch, csv_arch)
                if button == self.btn_celda1:
                    self.c1_verif = 1
                    self.celdacuadd = csv_arch
                elif button == self.btn_celda2:
                    self.c2_verif = 1
                    self.celdacuadi = csv_arch
                elif button == self.btn_celda3:
                    self.c3_verif = 1
                    self.celdaisqd = csv_arch
                elif button == self.btn_celda4:
                    self.c4_verif = 1
                    self.celdaisqi = csv_arch

            elif type == 'jump':
                csv_arch = txt_to_csv_jump(arch, csv_arch)
                if button == self.btn_jump1:
                    self.jump1_verif = 1
                    self.cmja = csv_arch
                elif button == self.btn_jump2:
                    self.jump2_verif = 1
                    self.cmj = csv_arch
                elif button == self.btn_jump3:
                    self.jump3_verif = 1
                    self.sj = csv_arch
                elif button == self.btn_jump4:
                    self.jump4_verif = 1
                    self.rj_opt = csv_arch

            elif type == 'run':
                csv_arch = txt_to_csv_cic(arch, csv_arch)
                # csv_process_run(csv_arch)

            elif type == 'cic':
                csv_arch = txt_to_csv_cic(arch, csv_arch)
                # csv_process_cic(csv_arch)
            
            # Cambiar la apariencia del botón

            print(f"Archivo convertido exitosamente en convertidor gral: {csv_arch}")
            # Actualizar el botón para indicar éxito
            button.config(style='Success.TButton', text=arch.split('/')[-1])
            
        
        except UnicodeDecodeError as e:
            print(f"Error al leer el archivo: {e}")
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")

        except Exception as e:
            print(f"Error al convertir el archivo: {e}")

    def _gen_pdf(self):
        if self.c1_verif and self.c2_verif and self.c3_verif and self.c4_verif == 1:
            for path in [self.celdacuadd, self.celdacuadi, self.celdaisqd, self.celdaisqi]:
                if not os.path.exists(path) or os.path.getsize(path) == 0:
                    raise ValueError(f"El archivo {path} no existe o está vacío")
            process_csv_celda(name=self.pct_name_var.get(), 
                              data_cuadd=self.celdacuadd, 
                              data_cuadi=self.celdacuadi, 
                              data_isqd=self.celdaisqd, 
                              data_isqi=self.celdaisqi, 
                              date_test=self.pct_date_var, 
                              window=self
                              )
            
        if self.jump1_verif and self.jump2_verif and self.jump3_verif and self.jump4_verif == 1:
            process_csv_jump(name=self.pct_name_var, 
                             data_cmj=self.cmj, 
                             data_cmja=self.cmja, 
                             data_sj=self.sj, 
                             data_rj_opt=self.rj_opt, 
                             date_test=self.pct_date_var, 
                             window=self, 
                             tipo='jump', 
                             mode=1
                             )

    def popkine(self):
        # Crear una ventana emergente
        pop = Toplevel(self)
        pop.title("KINE - Observaciones")
        pop.geometry("500x500")
        pop.rowconfigure(0, weight=1)
        pop.rowconfigure(1, weight=1)
        pop.columnconfigure(0, weight=1)
        pop.columnconfigure(1, weight=1)
        pop.resizable(True, False)
        pop.iconbitmap('C:\\Users\\gerog\\source\\lrh_cau_inform\\front\\bell.ico')

        lab = Label(pop, text="No va a haber un label, tengo que ver que va a ir")
        lab.grid(pady=10, row=0, column=0, columnspan=2, sticky='NSWE')

    def _help(self):
        # Crear una nueva ventana (Toplevel)
        help_window = Toplevel(self)
        help_window.title("Ayuda")
        help_window.geometry("300x200")

        # Agregar contenido a la ventana de ayuda
        label = Label(help_window, text="Este es el texto de ayuda.\nAquí se explica cómo usar la app.")
        label.grid(sticky='NSEW', pady=1, padx=1)

        # Botón para cerrar la ventana de ayuda
        close_button = ttk.Button(help_window, text="Cerrar", command=help_window.destroy)
        close_button.grid(sticky='NSEW', pady=1, padx=1)

    def exit_w(self):
        self.quit()
        self.destroy()
        sys.exit()

    def menu(self):
        menu_ppal = Menu(self)
        submenu_arch = Menu(menu_ppal, tearoff=False)
        submenu_open = Menu(submenu_arch, tearoff=False)
        submenu_open.add_command(label='.csv', command=self._opencsv) ## este va a ser el que abra el archivo, solo csv
        submenu_open.add_command(label='.txt', command=self._opentxt) ## este va a ser el que abra el archivo, solo txt
        submenu_arch.add_cascade(menu=submenu_open, label='Abrir')
        submenu_arch.add_command(label='Guardar', command=self._save)
        submenu_saveas = Menu(submenu_arch, tearoff=False)
        submenu_saveas.add_command(label='.pdf', command=self._saveaspdf)
        submenu_saveas.add_command(label='.txt')
        submenu_arch.add_cascade(menu=submenu_saveas, label='Guardar Como')
        submenu_arch.add_separator()
        submenu_arch.add_command(label='Cerrar', command=self.exit_w)
        submenu_arch2 = Menu(menu_ppal, tearoff=0)
        submenu_arch2.add_command(label='Acerca de', command=self._help)
        menu_ppal.add_cascade(menu=submenu_arch, label='Archivo')
        menu_ppal.add_cascade(menu=submenu_arch2, label='Ayuda')
        self.config(menu=menu_ppal)

    def _widgets(self):
        '''
        Labels & buttons
        '''
        def clean_entry(*args, entry):
            entry.set('')

        # Data
        def validate_date_format(*args):
            date_value = self.pct_date_var.get()  # Eliminar espacios en blanco
            # Si el campo tiene 10 caracteres y no coincide con el formato, restablecer
            if len(date_value) != 10 or not re.match(r'^\d{4}-\d{2}-\d{2}$', date_value):
                self.pct_date_var.set('YYYY-MM-DD')

        def validate_not_empty_name(*args):
            if not self.pct_name_var.get().strip():
                self.pct_name_var.set('Nombre y Apellido')

        # Configuración del campo de entrada
        self.pct_date_var = tkinter.StringVar(value='YYYY-MM-DD')
        self.pct_date = ttk.Entry(self, textvariable=self.pct_date_var)
        self.pct_date.grid(row=1, rowspan=2, column=7, sticky='EW', padx=5, pady=5)
        self.pct_date.bind('<FocusIn>', lambda event: clean_entry(entry=self.pct_date_var))
        self.pct_date.bind('<FocusOut>', validate_date_format)

        self.pct_name_var = tkinter.StringVar(value='Nombre y Apellido')
        self.pct_name = ttk.Entry(self, textvariable=self.pct_name_var)
        self.pct_name.grid(row=1, rowspan=2, column=6, sticky='EW', padx=5, pady=5)
        self.pct_name.bind('<FocusIn>', lambda event: clean_entry(entry=self.pct_name_var))
        self.pct_name.bind('<FocusOut>', validate_not_empty_name)

        # Movilidad
        label_mov = ttk.Label(self, text="Movilidad:")
        label_mov.grid(row=0, column=0, sticky='EW', padx=5, pady=5)
        
        self.mov1_var = tkinter.StringVar(value='Cadera')
        self.entry_mov1 = ttk.Entry(self, textvariable=self.mov1_var)
        self.entry_mov1.grid(row=0, column=1, sticky='EW', padx=5, pady=5)
        self.entry_mov1.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov1_var))

        self.mov2_var = tkinter.StringVar(value='Cadera')
        self.entry_mov2 = ttk.Entry(self, textvariable=self.mov2_var)
        self.entry_mov2.grid(row=0, column=2, sticky='EW', padx=5, pady=5)
        self.entry_mov2.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov2_var))

        self.mov3_var = tkinter.StringVar(value='Cadera')
        self.entry_mov3 = ttk.Entry(self, textvariable=self.mov3_var)
        self.entry_mov3.grid(row=0, column=3, sticky='EW', padx=5, pady=5)
        self.entry_mov3.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov3_var))

        self.mov4_var = tkinter.StringVar(value='Cadera')
        self.entry_mov4 = ttk.Entry(self, textvariable=self.mov4_var)
        self.entry_mov4.grid(row=0, column=4, sticky='EW', padx=5, pady=5)
        self.entry_mov4.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov4_var))

        self.mov5_var = tkinter.StringVar(value='Tobillo')
        self.entry_mov5 = ttk.Entry(self, textvariable=self.mov5_var)
        self.entry_mov5.grid(row=0, column=5, sticky='EW', padx=5, pady=5)
        self.entry_mov5.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov5_var))

        self.mov6_var = tkinter.StringVar(value='Tobillo')
        self.entry_mov6 = ttk.Entry(self, textvariable=self.mov6_var)
        self.entry_mov6.grid(row=0, column=6, sticky='EW', padx=5, pady=5)
        self.entry_mov6.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov6_var))

        self.mov7_var = tkinter.StringVar(value='Psoas')
        self.entry_mov7 = ttk.Entry(self, textvariable=self.mov7_var)
        self.entry_mov7.grid(row=0, column=7, sticky='EW', padx=5, pady=5)
        self.entry_mov7.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov7_var))

        self.mov8_var = tkinter.StringVar(value='Psoas')
        self.entry_mov8 = ttk.Entry(self, textvariable=self.mov8_var)
        self.entry_mov8.grid(row=0, column=8, sticky='EW', padx=5, pady=5)
        self.entry_mov8.bind('<FocusIn>', lambda event: clean_entry(entry=self.mov8_var))

        # Celda
        label_celda = ttk.Label(self, text="Celda:")
        label_celda.grid(row=1, column=0, sticky='EW', padx=5, pady=5)

        self.btn_celda1 = ttk.Button(self, text='CUAD D', command=lambda: self._conv_txt_to_csv(self.celdacuadd, self.btn_celda1, 'celda'))
        self.btn_celda1.grid(row=1, column=1, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        self.btn_celda2 = ttk.Button(self, text='CUAD I', command=lambda: self._conv_txt_to_csv(self.celdacuadi, self.btn_celda2, 'celda'))
        self.btn_celda2.grid(row=1, column=2, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        self.btn_celda3 = ttk.Button(self, text='ISQ D', command=lambda: self._conv_txt_to_csv(self.celdaisqd, self.btn_celda3, 'celda'))
        self.btn_celda3.grid(row=1, column=3, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        self.btn_celda4 = ttk.Button(self, text='ISQ I', command=lambda: self._conv_txt_to_csv(self.celdaisqi, self.btn_celda4, 'celda'))
        self.btn_celda4.grid(row=1, column=4, columnspan=1, sticky='NSEW', pady=1, padx=1)

        # MC Gill
        label_mcgill = ttk.Label(self, text="MC Gill:")
        label_mcgill.grid(row=2, column=0, sticky='EW', padx=5, pady=5)

        self.mcg1_var = tkinter.StringVar(value='Frente')
        self.entry_mcg1 = ttk.Entry(self, textvariable=self.mcg1_var)
        self.entry_mcg1.grid(row=2, column=1, sticky='EW', padx=5, pady=5)
        self.entry_mcg1.bind('<FocusIn>', lambda event: clean_entry(entry=self.mcg1_var))

        self.mcg2_var = tkinter.StringVar(value='Trasero')
        self.entry_mcg2 = ttk.Entry(self, textvariable=self.mcg2_var)
        self.entry_mcg2.grid(row=2, column=2, sticky='EW', padx=5, pady=5)
        self.entry_mcg2.bind('<FocusIn>', lambda event: clean_entry(entry=self.mcg2_var))

        self.mcg3_var = tkinter.StringVar(value='Lat I')
        self.entry_mcg3 = ttk.Entry(self, textvariable=self.mcg3_var)
        self.entry_mcg3.grid(row=2, column=3, sticky='EW', padx=5, pady=5)
        self.entry_mcg3.bind('<FocusIn>', lambda event: clean_entry(entry=self.mcg3_var))

        self.mcg4_var = tkinter.StringVar(value='Lat D')
        self.entry_mcg4 = ttk.Entry(self, textvariable=self.mcg4_var)
        self.entry_mcg4.grid(row=2, column=4, sticky='EW', padx=5, pady=5)
        self.entry_mcg4.bind('<FocusIn>', lambda event: clean_entry(entry=self.mcg4_var))

        # Saltos
        label_saltos = ttk.Label(self, text="Saltos:")
        label_saltos.grid(row=3, column=0, sticky='EW', padx=5, pady=5)

        self.btn_jump1 = ttk.Button(self, text='CMJ A', command=lambda: self._conv_txt_to_csv(self.cmja, self.btn_jump1, 'jump'))
        self.btn_jump1.grid(row=3, column=1, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        self.btn_jump2 = ttk.Button(self, text='CMJ', command=lambda: self._conv_txt_to_csv(self.cmj, self.btn_jump2, 'jump'))
        self.btn_jump2.grid(row=3, column=2, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        self.btn_jump3 = ttk.Button(self, text='SJ', command=lambda: self._conv_txt_to_csv(self.sj, self.btn_jump3, 'jump'))
        self.btn_jump3.grid(row=3, column=3, columnspan=1, sticky='NSEW', pady=1, padx=1)

        # [opcional]
        self.btn_jump4 = ttk.Button(self, text='RJ[opc]', command=lambda: self._conv_txt_to_csv(self.rj_opt, self.btn_jump4, 'jump'))
        self.btn_jump4.grid(row=3, column=4, columnspan=1, sticky='NSEW', pady=1, padx=1)

        # Running
        label_run = ttk.Label(self, text="Running:")
        label_run.grid(row=4, column=0, sticky='EW', padx=5, pady=5)

        btn_run1 = ttk.Button(self, text='Vel 1', command=lambda: self._conv_txt_to_csv(self.run1, btn_run1, 'run'))
        btn_run1.grid(row=4, column=1, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        btn_run2 = ttk.Button(self, text='Vel 2', command=lambda: self._conv_txt_to_csv(self.run2, btn_run2, 'run'))
        btn_run2.grid(row=4, column=2, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        btn_run3 = ttk.Button(self, text='Vel 3', command=lambda: self._conv_txt_to_csv(self.run3, btn_run3, 'run'))
        btn_run3.grid(row=4, column=3, columnspan=1, sticky='NSEW', pady=1, padx=1)

        # Ciclismo
        label_cic = ttk.Label(self, text="Ciclismo:")
        label_cic.grid(row=5, column=0, sticky='EW', padx=5, pady=5)

        btn_cic1 = ttk.Button(self, text='Vel 1', command=lambda: self._conv_txt_to_csv(self.cic1, btn_cic1, 'cic'))
        btn_cic1.grid(row=5, column=1, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        btn_cic2 = ttk.Button(self, text='Vel 2', command=lambda: self._conv_txt_to_csv(self.cic2, btn_cic2, 'cic'))
        btn_cic2.grid(row=5, column=2, columnspan=1, sticky='NSEW', pady=1, padx=1)
        
        btn_cic3 = ttk.Button(self, text='Vel 3', command=lambda: self._conv_txt_to_csv(self.cic3, btn_cic3, 'cic'))
        btn_cic3.grid(row=5, column=3, columnspan=1, sticky='NSEW', pady=1, padx=1)

        # KINE
        label_kine = ttk.Label(self, text="KINE:")
        label_kine.grid(row=6, column=0, sticky='EW', padx=5, pady=5)
        btn_kin = ttk.Button(self, text='OBS', command=lambda: self.popkine())
        btn_kin.grid(row=6, column=1, columnspan=4, sticky='NSEW', pady=1, padx=1)

        # CELDA RE-EVS
        label_celda = ttk.Label(self, text="Celda Re-Ev:")
        label_celda.grid(row=1, column=0, sticky='EW', padx=5, pady=5)

        self.re_ev_celda1 = ttk.Button(self, text='CUAD D 2.0', command=lambda: self._conv_txt_to_csv(self.celdacuadd2, self.re_ev_celda1, 'celda'))
        self.re_ev_celda1.grid(column=1, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev_celda2 = ttk.Button(self, text='CUAD I 2.0', command=lambda: self._conv_txt_to_csv(self.celdacuadi2, self.re_ev_celda2, 'celda'))
        self.re_ev_celda2.grid(column=2, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev_celda3 = ttk.Button(self, text='ISQ D 2.0', command=lambda: self._conv_txt_to_csv(self.celdaisqd2, self.re_ev_celda3, 'celda'))
        self.re_ev_celda3.grid(column=3, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev_celda4 = ttk.Button(self, text='ISQ I 2.0', command=lambda: self._conv_txt_to_csv(self.celdaisqi2, self.re_ev_celda4, 'celda'))
        self.re_ev_celda4.grid(column=4, columnspan=1, row=7, rowspan=1, sticky='NSEW')

        self.re_ev2_celda1 = ttk.Button(self, text='CUAD D 3.0', command=lambda: self._conv_txt_to_csv(self.celdacuadd3, self.re_ev2_celda1, 'celda'))
        self.re_ev2_celda1.grid(column=5, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev2_celda2 = ttk.Button(self, text='CUAD I 3.0', command=lambda: self._conv_txt_to_csv(self.celdacuadi3, self.re_ev2_celda2, 'celda'))
        self.re_ev2_celda2.grid(column=6, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev2_celda3 = ttk.Button(self, text='ISQ D 3.0', command=lambda: self._conv_txt_to_csv(self.celdaisqd3, self.re_ev2_celda3, 'celda'))
        self.re_ev2_celda3.grid(column=7, columnspan=1, row=7, rowspan=1, sticky='NSEW')
        
        self.re_ev2_celda4 = ttk.Button(self, text='ISQ I 3.0', command=lambda: self._conv_txt_to_csv(self.celdaisqi3, self.re_ev2_celda4, 'celda'))
        self.re_ev2_celda4.grid(column=8, columnspan=1, row=7, rowspan=1, sticky='NSEW')

        # 
        self.re_ev_ =
        self.re_ev.grid(column=0, columnspan=9, row=8, rowspan=1, sticky='NSEW')

        self.re_ev_ =
        self.re_ev.grid(column=0, columnspan=9, row=9, rowspan=1, sticky='NSEW')

        # Botón para PDF
        self.btn_save = ttk.Button(self, text='GENERAR PDF', command=self._gen_pdf)
        self.btn_save.grid(row=10, column=0, columnspan=8, sticky='NSEW', pady=1, padx=1)




    def _saveastxt(self):  ## TODO MODIFICAR PARA QUE GUARDE COMO CSV
        try:
            self.arch = asksaveasfile(
                defaultextension='.txt',
                filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')]
            )

            # Verifica si se seleccionó un archivo
            if not self.arch:
                return  # Si el usuario cancela, simplemente retorna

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
            self.arch = asksaveasfile(
                defaultextension='.pdf',
                filetypes=[('Archivos pdf', '*.pdf'), ('Todos los archivos', '*.*')]
            )

            # Verifica si se seleccionó un archivo
            if not self.arch:
                return  # Si el usuario cancela, simplemente retorna

            # Crear PDF
            c = canvas.Canvas(self.arch.name)
            text = self.txt.get(1.0, tkinter.END)

            # Configurar texto en PDF
            c.setFont("Times-Roman", 12)
            lines = text.splitlines()

            y = 800  # Posición inicial en Y
            for line in lines:
                c.drawString(50, y, line)
                y -= 15
                if y < 40:  # Salto de página
                    c.showPage()
                    c.setFont("Times-Roman", 12)
                    y = 800

            c.save()

            # Actualiza la barra de progreso
            self._bar()

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def _save(self):
        if self.open_arch:
            with open(self.open_arch.name, 'w') as self.arch:
                txt = self.txt.get(1.0, tkinter.END)
                self.arch.write(txt)
                self.title(f'Editor de Texto: {self.open_arch.name}')
                self._bar()
        else:
            self._saveastxt()

    def _opencsv(self):
        ...

    def _opentxt(self):
        try:
            # Selecciono archivo para abrir
            self.open_arch = askopenfile(defaultextension='.txt',
                                         filetypes=[('Archivos de texto', '*.txt'), ('Todos los archivos', '*.*')],
                                         mode='r+'
                                         )
            if not self.open_arch:
                return  # Si no selecciona un archivo, simplemente salgo

            # Elimino texto anterior si es que lo habia
            self.coments1.delete(1.0, tkinter.END)

            # Leo el contenido directamente
            txt = self.open_arch.read()
            self.coments1.insert(1.0, txt)

            # Actualizo el título con el nombre del archivo
            self.title(f'*Editor de Texto: {self.open_arch.name}')

            # Cierro el archivo después de usarlo
            self.open_arch.close()

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def _saveas(self):
        # llama a una ventana que da dos opciones pdf o txt
        # Crear una ventana emergente
        popup = Toplevel(self)
        popup.title("Seleccionar formato")
        popup.geometry("175x100")
        popup.rowconfigure(0, weight=1)
        popup.rowconfigure(1, weight=1)
        popup.columnconfigure(0, weight=1)
        popup.columnconfigure(1, weight=1)
        popup.resizable(True, False)
        popup.iconbitmap('bell.ico')

        lab = Label(popup, text="Seleccione el formato:")
        lab.grid(pady=10, row=0, column=0, columnspan=2, sticky='NSWE')

        # Botón para guardar como TXT
        def save_csv():
            popup.destroy()
            self._saveascsv()

        # Botón para guardar como PDF
        def save_pdf():
            popup.destroy()
            self._saveaspdf()

        # Crear botones
        btn_txt = ttk.Button(popup, text="CSV", command=save_csv, width=10)
        btn_txt.grid(row=1, column=0, padx=20, pady=10)

        btn_pdf = ttk.Button(popup, text="PDF", command=save_pdf, width=10)
        btn_pdf.grid(row=1, column=1, padx=20, pady=10)


if __name__ == '__main__':
    window = Window()
    window.mainloop()

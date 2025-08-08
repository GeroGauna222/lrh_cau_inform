import pandas as pd
from src.polar_graph import polar_graph_ind_cell, polar_graph_comp_cell
from src.pdf_gen import time_vs_force_cell_pdf, polar_graph_pdf, time_vs_force_comp_cell_pdf
import os
from PyPDF2 import PdfMerger
from src.model import pop_comments

def process_csv_celda(name: str, data_cuadd: str, data_cuadi: str, data_isqd: str, data_isqi: str, date_test: str, window):
    # la idea es que cuando el usuario toque el botón de generar, se vayan mostrando los graficos realizados, 
    # para poder comentar en base a lo que se vea en ellos. Esa info se guarda y se pasa como comments, lista de strs.

    # Leer los datos desde archivos CSV
    data_cuadd = pd.read_csv(data_cuadd)
    data_cuadi = pd.read_csv(data_cuadi)
    data_isqd = pd.read_csv(data_isqd)
    data_isqi = pd.read_csv(data_isqi)

    # Extraer etiquetas y variables de los datos
    labels = ["Extensores derechos", "Flexores derechos", "Extensores izquierdos","Flexores izquierdos"]
    vars_max = [
        data_cuadd["Fuerza(kg)"].max(),
        data_isqd["Fuerza(kg)"].max(),
        data_cuadi["Fuerza(kg)"].max(),
        data_isqi["Fuerza(kg)"].max()
        ]

    # Guardar las listas en una lista
    vars_full = [
        data_cuadd["Fuerza(kg)"].tolist(), 
        data_cuadi["Fuerza(kg)"].tolist(), 
        data_isqd["Fuerza(kg)"].tolist(), 
        data_isqi["Fuerza(kg)"].tolist()
        ]
    
    # Crear carpeta de salida si no existe
    output_dir = os.path.join(os.getcwd(), "outputs")
    os.makedirs(output_dir, exist_ok=True)

    png_polar = polar_graph_ind_cell(name=name, variables=vars_max, etiquetas=labels, date_test=date_test, title="Fuerza máxima de muslos", type="celda")
    comment = pop_comments(window=window, path=png_polar, title="Comentarios - Grafico Polar")
    pdf_polar = polar_graph_pdf(image=png_polar, name=name, date=date_test, comments=comment, title="Gráfica Polar de Fuerza de Muslos")

    # Verificación visual: marco como cargados, ya lo hace en window.py
    #window.btn_celda1.config(style='Success.TButton')
    #window.btn_celda2.config(style='Success.TButton')
    #window.btn_celda3.config(style='Success.TButton')
    window.btn_save.config(style='Success.TButton')
    
    # Crear un PDF con los gráficos y comentarios
    pdf_t_vs_f = time_vs_force_cell_pdf(name, vars_full, labels, date_test, "Tiempo vs Fuerza de muslos", "celda", window)

    # Unir ambos PDFs
    pdf_output = os.path.join(output_dir, f"{name}_celda.pdf")
    merger = PdfMerger()
    merger.append(pdf_t_vs_f)
    merger.append(pdf_polar)
    merger.write(pdf_output)
    merger.close()

    print(f"PDF final generado: {pdf_output}")

def process_csv_celda_rev(name: str, data_cuadd: list, data_cuadi: list, data_isqd: list, data_isqi: list, date_test: str, window):
    # la idea es que cuando el usuario toque el botón de generar, se vayan mostrando los graficos realizados, 
    # para poder comentar en base a lo que se vea en ellos. Esa info se guarda y se pasa como comments, lista de strs.

    # Extraer etiquetas y variables de los datos
    labels = ["Extensores derechos", "Flexores derechos", "Extensores izquierdos","Flexores izquierdos"]
    # Leer los datos desde archivos CSV de la primera toma
    def cargar_toma(cuadd, cuadi, isqd, isqi):
        df_cuadd = pd.read_csv(cuadd)
        df_cuadi = pd.read_csv(cuadi)
        df_isqd = pd.read_csv(isqd)
        df_isqi = pd.read_csv(isqi)

        maximos = [
            df_cuadd["Fuerza(kg)"].max(),
            df_isqd["Fuerza(kg)"].max(),
            df_cuadi["Fuerza(kg)"].max(),
            df_isqi["Fuerza(kg)"].max()
        ]

        lista_completa = [
            df_cuadd["Fuerza(kg)"].tolist(),
            df_cuadi["Fuerza(kg)"].tolist(),
            df_isqd["Fuerza(kg)"].tolist(),
            df_isqi["Fuerza(kg)"].tolist()
        ]

        return maximos, lista_completa

    # Cargar tomas
    vars_max = []
    vars_full = [[] for _ in range(4)]

    for i in range(len(data_cuadd)):
        if data_cuadd[i] and os.path.exists(data_cuadd[i]):
            maximos, lista_completa = cargar_toma(data_cuadd[i], data_cuadi[i], data_isqd[i], data_isqi[i])
            vars_max.append(maximos)
            for j in range(4):
                vars_full[j].append(lista_completa[j])
    
    # Crear carpeta de salida si no existe
    output_dir = os.path.join(os.getcwd(), "outputs")
    os.makedirs(output_dir, exist_ok=True)

    png_polar = polar_graph_comp_cell(name=name, variables=vars_max, etiquetas=labels, date_test=date_test, title="Fuerza máxima de muslos", type="celda")
    comment = pop_comments(window=window, path=png_polar, title="Comentarios - Grafico Polar")
    pdf_polar = polar_graph_pdf(image=png_polar, name=name, date=date_test, comments=comment, title="Gráfica Polar de Fuerza de Muslos")

    # Verificación visual: marco como cargados, ya lo hace en window.py
    #window.btn_celda1.config(style='Success.TButton')
    #window.btn_celda2.config(style='Success.TButton')
    #window.btn_celda3.config(style='Success.TButton')
    window.btn_save.config(style='Success.TButton')
    
    # Crear un PDF con los gráficos y comentarios
    pdf_t_vs_f = time_vs_force_comp_cell_pdf(name, vars_full, labels, date_test, "Tiempo vs Fuerza de muslos", "celda", window)

    # Unir ambos PDFs
    pdf_output = os.path.join(output_dir, f"{name}_celda.pdf")
    merger = PdfMerger()
    merger.append(pdf_t_vs_f)
    merger.append(pdf_polar)
    merger.write(pdf_output)
    merger.close()

    print(f"PDF final generado: {pdf_output}")

def process_csv_run(file_path):
    ...

def process_csv_cic(file_path):
    ...
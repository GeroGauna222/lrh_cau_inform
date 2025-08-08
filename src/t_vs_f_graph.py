from datetime import datetime
import pandas as pd
import numpy as np
import io
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from typing import List
import tkinter as tk

def time_vs_force_cell_png(name: str, vars: List[List[float]], labels: List[str]) -> List[str]: # return png path
# Crear gráficos de índice vs fuerza para cada conjunto de datos
    png_list = []
    for i, data in enumerate(vars):
        plt.figure()
        plt.plot(range(len(data)), data, marker='')
        plt.title(f"{labels[i]} - Índice vs Fuerza")
        plt.xlabel("Índice")
        plt.ylabel("Fuerza (kg)")
        plt.grid(True)
        file_path = f"{name.replace(' ', '_')}_{labels[i].replace(' ', '_')}_indice_vs_fuerza.png"
        plt.savefig(file_path)
        png_list.append(file_path)
        plt.close()
    
    return png_list

def time_vs_force_comp_cell_png(name: str, vars: List[List[List[float]]], labels: List[str]) -> List[str]:
    """
    Genera gráficos comparativos índice vs fuerza para múltiples tomas.
    - vars: lista de 4 elementos (cuadd, cuadi, isqd, isqi), cada uno con 2 o 3 listas (curvas).
    - labels: nombres de los grupos musculares.
    - return: lista de paths a los PNG generados.
    """
    png_list = []
    colores = ['#1f77b4', '#2ca02c', '#ff7f0e']  # azul, verde, naranja

    for i, grupo in enumerate(vars):
        plt.figure()
        for j, curva in enumerate(grupo):
            label = f"Toma {j+1}"
            plt.plot(range(len(curva)), curva, color=colores[j % len(colores)], label=label)

        plt.title(f"{labels[i]} - Índice vs Fuerza")
        plt.xlabel("Índice")
        plt.ylabel("Fuerza (kg)")
        plt.grid(True)
        plt.legend()

        # Guardar PNG
        file_path = f"{name.replace(' ', '_')}_{labels[i].replace(' ', '_')}_indice_vs_fuerza_comp.png"
        plt.savefig(file_path)
        png_list.append(file_path)
        plt.close()

    return png_list

def time_vs_force_jump_png(name: str, data_df: List[pd.DataFrame], fs:List[int], date_test: str, tipo: List[str]) -> List[str]:
    
    jump_height = []
    max_up_force_d = []
    max_up_force_i = []
    max_down_force_d = []
    max_down_force_i = []
    max_down_time_d = []
    max_down_time_i = []
    png_list = []
    for j, data in enumerate(data_df):
    
        labels = ["X (D)","Y (D)","Z (D)","X (I)","Y (I)","Z (I)"]
        vars_full = [data.iloc[:, i].tolist() for i in range(6)]

        # tomo maximo en Z y tiempo en el aire

        min_index_z_d = data["Z (D)"].idxmin()
        min_index_z_i = data["Z (I)"].idxmin()

        max_values_z_up = [
            float(data["Z (D)"].iloc[:min_index_z_d].max()),
            float(data["Z (I)"].iloc[:min_index_z_i].max())
        ]
        max_up_force_d.append(max_values_z_up[0])
        max_up_force_i.append(max_values_z_up[1])

        max_values_z_down = [
            float(data["Z (D)"].iloc[min_index_z_d:].max()),
            float(data["Z (I)"].iloc[min_index_z_i:].max())
        ]
        max_down_force_d.append(max_values_z_down[0])
        max_down_force_i.append(max_values_z_down[1])

        frec = fs[j]

        t = np.arange(len(data)) / frec

        if j == 0:
            weight_newtons = (data["Z (D)"][0] + data["Z (I)"][0])
            injury_index = weight_newtons * 3.5

        air_data_d = data[data["Z (D)"] < 3]["Z (D)"].tolist()
        air_data_i = data[data["Z (I)"] < 3]["Z (I)"].tolist()

        max_down_time = (data[data["Z (D)"] == max_values_z_down[0]].index - data[data["Z (D)"].isin([air_data_d[-1]])].index[-1]) / frec
        max_down_time_d.append(max_down_time[0])
        max_down_time = (data[data["Z (I)"] == max_values_z_down[1]].index - data[data["Z (I)"].isin([air_data_i[-1]])].index[-1]) / frec
        max_down_time_i.append(max_down_time[0])

        air_time_d = len(air_data_d) / frec
        air_time_i = len(air_data_i) / frec
        air_time = (air_time_d + air_time_i) / 2
        jump_height.append(1/8 * 9,81 * (air_time)^2)

        # Crear un DataFrame a partir de vars_full y labels
        #vars_df = pd.DataFrame({label: var for label, var in zip(labels, vars_full)})

        # Grafico de x 
        plt.figure(figsize=(10, 6))
        plt.plot(data["X (D)"], label="X (D)", color='blue', linewidth=2)
        plt.plot(data["X (I)"], label="X (I)", color='gold', linewidth=2)
        plt.axhline(y=0, color='gray', linestyle='--', linewidth=1)
        plt.title("Fuerzas Anteroposteriores", fontsize=16, fontweight='bold')
        plt.xlabel("", fontsize=14)
        plt.ylabel("Fuerza [N]", fontsize=14)
        plt.xlim(0, len(data["Z (D)"]))
        plt.scatter(data["X (D)"].idxmax(), data["X (D)"].max(), color='blue', label=f'{data["X (D)"].max()}', zorder=5)
        plt.scatter(data["X (I)"].idxmax(), data["X (I)"].max(), color='gold', label=f'{data["X (I)"].max()}', zorder=5)
        plt.scatter(data["X (D)"].idxmin(), data["X (D)"].min(), color='blue', label=f'{data["X (D)"].min()}', zorder=5)
        plt.scatter(data["X (I)"].idxmin(), data["X (I)"].min(), color='gold', label=f'{data["X (I)"].min()}', zorder=5)
        plt.legend()
        plt.grid()
        plt.tight_layout()
        file_path = f"{name.replace(' ', '_')}_{date_test.replace(' ', '_')}_{tipo[j].replace(' ', '_')}_x.png"
        plt.savefig(file_path)
        plt.close()
        png_list.append(file_path)

        # Grafico de y
        plt.figure(figsize=(10, 6))
        plt.plot(data["Y (D)"], label="Y (D)", color='blueviolet', linewidth=2)
        plt.plot(data["Y (I)"], label="Y (I)", color='goldenrod', linewidth=2)
        plt.axhline(y=0, color='gray', linestyle='--', linewidth=1)
        plt.title("Fuerzas Mediolaterales", fontsize=16, fontweight='bold')
        plt.xlabel("", fontsize=14)
        plt.ylabel("Fuerza [N]", fontsize=14)
        plt.xlim(0, len(data["Z (D)"]))
        max_y_d = data["Y (D)"].max()
        max_y_i = data["Y (I)"].min() 
        plt.scatter(data["Y (D)"].idxmax(), max_y_d, color='blueviolet', label=f'{max_y_d}', zorder=5)
        plt.scatter(data["Y (I)"].idxmin(), max_y_i, color='goldenrod', label=f'{abs(max_y_i)}', zorder=5)
        plt.legend()
        plt.grid()
        plt.tight_layout()
        file_path = f"{name.replace(' ', '_')}_{date_test.replace(' ', '_')}_{tipo[j].replace(' ', '_')}_y.png"
        plt.savefig(file_path)
        plt.close()
        png_list.append(file_path)

        # Grafico de z
        plt.figure(figsize=(10, 6))
        plt.plot(data["Z (D)"], label="Z (D)", color='darkmagenta', linewidth=2)
        plt.plot(data["Z (I)"], label="Z (I)", color='orange', linewidth=2)
        plt.scatter(data[data["Z (D)"] == max_values_z_down[0]].index, max_values_z_down[0], color='darkmagenta', label=f'{max_values_z_down[0]}', zorder=5)
        plt.scatter(data[data["Z (I)"] == max_values_z_down[1]].index, max_values_z_down[1], color='orange', label=f'{max_values_z_down[1]}', zorder=5)
        plt.scatter(data[data["Z (D)"] == max_values_z_up[0]].index, max_values_z_up[0], color='darkmagenta', label=f'{max_values_z_up[0]}', zorder=5)
        plt.scatter(data[data["Z (I)"] == max_values_z_up[1]].index, max_values_z_up[1], color='orange', label=f'{max_values_z_up[1]}', zorder=5)
        plt.axhline(y=0, color='gray', linestyle='--', linewidth=1)
        plt.axhline(y=injury_index, color='red', linestyle='--', linewidth=1, label='Injury Index')
        plt.axhline(y=weight_newtons, color='green', linestyle='--', linewidth=1, label='Weight')
        plt.title("Fuerzas verticales", fontsize=16, fontweight='bold')
        plt.xlabel("", fontsize=14)
        plt.ylabel("Fuerza [N]", fontsize=14)
        plt.xlim(0, len(data["Z (D)"]))
        plt.legend()
        plt.grid()
        plt.tight_layout()
        file_path = f"{name.replace(' ', '_')}_{date_test.replace(' ', '_')}_{tipo[j].replace(' ', '_')}_z.png"
        plt.savefig(file_path)
        plt.close()
        png_list.append(file_path)

    # Ultimo PNG: Tabla

    # Datos para la tabla
    table_data = [
        ["Variable", "CMJA", "CMJ", "SJ", "RJ"],
        ["", "Extensores", "Flexores", "Extensores", "Flexores", "Extensores", "Flexores", "Extensores", "Flexores"],
        ["Altura de salto", f"{jump_height[0]:.2f} cm", f"{jump_height[1]:.2f} cm", f"{jump_height[2]:.2f} cm", f"{jump_height[3]:.2f} cm"],
        ["Peso", f"{weight_newtons / 10:.2f} kg"],
        ["Tiempo de salto", f"{air_time:.2f} s"],
        ["Tiempo de caída al máximo", f"{max_down_time:.2f} s"],
        ["Para índice lesivo", f"{injury_index:.2f} N"], 
        ["Fuerza máxima en Z (D)", f"{max_values_z_down[0]:.2f} N"],
        ["Fuerza máxima en Z (I)", f"{max_values_z_down[1]:.2f} N"],
        ["Fuerza mínima en Z (D)", f"{max_values_z_up[0]:.2f} N"],
        ["Fuerza mínima en Z (I)", f"{max_values_z_up[1]:.2f} N"],
    ]

    df = pd.DataFrame([
        ['', '', '', weight_newtons / 10, '', '', '', ''],
        [max_up_force_d[0], max_up_force_i[0], max_up_force_d[1], max_up_force_i[1], max_up_force_d[2], max_up_force_i[2], max_up_force_d[3], max_up_force_i[3]],
        [2, 2, 2, 2, 2, 2, 2, 2],
        [jump_height[0], '', jump_height[1], '', jump_height[2], '', jump_height[3], ''],
        [3, 3, 3, 3, 3, 3, 3, 3],
        [4, 4, 4, 4, 4, 4, 4, 4],
        [5, '', 5, '', 5, '', 5, ''],
        [6, 6, 6, 6, 6, 6, 6, 6],
        ['', '', '', 7, '', '', '', '']
        ],
    index=pd.Index(["Peso", "Fuerza Maxima de salto", "Tiempo de caída al máximo", "Altura de salto", "Para índice lesivo", "Indice de ut. de brazos", "Indice de elasticidad", "Indice lesivo de cada pie", "Indice lesivo total"]),
    columns=pd.MultiIndex.from_product([["CMJA", "CMJ", "SJ", "RJ"],["DER", "IZQ"]], names=['Salto:', 'Pierna:']))

    s = df.style.format(lambda x: f"{x:.0f}" if isinstance(x, (int, float)) else x)

    index_names = {
        'selector': '.index_name',
        'props': 'font-style: italic; color: darkgrey; font-weight:normal;'
    }
    headers_clr = {
        'selector': 'th:not(.index_name)',
        'props': 'background-color: #000066; color: white;text-align: center;'
    }
    for_weight = {
        'selector': 'td:nth-child(5)',  # Cambiar a la columna específica que deseas afectar
        'props': 'text-align: right;'
    }
    headers_font = [
        {'selector': 'th.col_heading', 'props': [('text-align', 'center')]},
        {'selector': 'th.col_heading.level0', 'props': [('font-size', '1.5em')]},
        {'selector': 'td', 'props': [('text-align', 'right'), ('font-weight', 'bold')]}
    ]

    s = s.set_table_styles([headers_clr, index_names], axis=0, overwrite=False)
    s = s.set_table_styles(headers_font, axis=1, overwrite=False)
    s = s.set_table_styles([for_weight], axis=0, overwrite=False)

    def highlighter_peso(x):
        style_low = "background-color: #EE2E31; color: white; font-weight: bold; font-size: 1.5em;"     # Rojo
        style_mid = "background-color: #FFD700; color: black; font-weight: bold; font-size: 1.5em;"     # Amarillo
        style_high = "background-color: #31D843; color: white; font-weight: bold; font-size: 1.5em;"    # Verde

        style_low_grl = "background-color: #EE2E31; color: white; font-weight: bold;"     # Rojo
        style_mid_grl = "background-color: #FFD700; color: black; font-weight: bold;"     # Amarillo
        style_high_grl = "background-color: #31D843; color: white; font-weight: bold;"    # Verde

        style_low_4 = "background-color: #EE2E31; color: white; font-weight: bold; font-size: 1.15em;"     # Rojo
        style_mid_4 = "background-color: #FFD700; color: black; font-weight: bold; font-size: 1.15em;"     # Amarillo
        style_high_4 = "background-color: #31D843; color: white; font-weight: bold; font-size: 1.15em;"    # Verde

        # Definí tus límites
        low_weight = 3 # segun weight
        high_weight = 6 # segun weight
        low_inj = 2 # segun injury index
        high_inj = 4 # segun injury index
        low_elast = 2 # segun index
        high_elast = 4 # segun index

        if x.name == "Para índice lesivo":  # Podés cambiar por cualquier fila
            return [
                style_low_grl if val < low_elast else
                style_high_grl if val > high_elast else
                style_mid_grl for val in x
            ]
        elif x.name == "Peso":
            for val in x:
                if type(val)==int or type(val)==float:
                    if float(val) < low_weight:
                        return [style_high] * 8
                    elif float(val) > high_weight:
                        return [style_low] * 8
                    else:
                        return [style_mid] * 8
        elif x.name == "Indice lesivo total":
            for val in x:
                if type(val)==int or type(val)==float:
                    if float(val) < low_inj:
                        return [style_high] * 8
                    elif float(val) > high_inj:
                        return [style_low] * 8
                    else:
                        return [style_mid] * 8
        elif x.name == "Indice de elasticidad":
            for val in x:
                if type(val)==int or type(val)==float:
                    if float(val) < low_elast:
                        return [style_high_4] * 8
                    elif float(val) > high_elast:
                        return [style_low_4] * 8
                    else:
                        return [style_mid_4] * 8
        else:
            return [""] * len(x)  # Sin estilo para el resto
        
        
        
    s = s.apply(highlighter_peso, axis=1)
    s

    return png_list
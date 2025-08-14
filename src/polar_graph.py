import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_rgba
from src.model import ask
from src.prompts import injection_prompts_user, injection_prompts_system

def grafico_polar(nombre_jugadora, tipo, etiquetas, variables, largo, fecha_test, color_list):
    # Asignar un ángulo a cada etiqueta
    angulos = np.linspace(0, 2 * np.pi, len(etiquetas), endpoint=False)
    angulos = np.append(angulos, angulos[:1])  # Añadir el primer ángulo al final para cerrar el círculo

    # Añadir el primer valor al final de cada conjunto de variables para cerrar el círculo
    for i in range(largo):
        variables[i] += variables[i][:1]

    # Crear el gráfico polar
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})

    # Definir colores y alfas
    COLOR_MAP = {
        'morado': 'm',
        'azul': 'b',
        'verde': 'g'
    }

    for i in range(largo):
        # Determinar el color y la opacidad según el valor en color_list
        if color_list[i] < 3:
            color = COLOR_MAP['morado']
            alfa = (color_list[i] - 2) / 2
        elif 3 < color_list[i] < 4:
            color = COLOR_MAP['azul']
            alfa = (color_list[i] - 3) / 2
        elif 4 < color_list[i] < 5:
            color = COLOR_MAP['verde']
            alfa = (color_list[i] - 3) / 2

        # Colocar atributos al gráfico polar
        ax.plot(angulos, variables[i], marker='o', color=color)
        ax.fill_between(angulos, variables[i], alpha=alfa, label=fecha_test[i], color=color)

    # Personalizar el gráfico
    ax.set_theta_offset(np.pi / 2)  # Ajustar la posición inicial del primer eje
    ax.set_theta_direction(-1)  # Cambiar la dirección del eje polar (sentido antihorario)
    ax.set_rlabel_position(120)  # Posición de las etiquetas radiales
    ax.set_xticks(angulos[:-1])  # Colocar las etiquetas en los ángulos adecuados
    ax.set_xticklabels(etiquetas, ha='center')

    ax.legend()

    # Guardar el gráfico como PNG
    plt.savefig(f"{nombre_jugadora}_{tipo}_polar.png")

def polar_graph_ind_cell(name: str, variables: list, etiquetas: list, date_test: str, title: str, type: str) -> str:
    """
    Genera un gráfico polar para la primer toma.
    - variables: lista de 4 valores: caud-d/i, isq-d/i.
    - etiquetas: lista con 4 etiquetas: cuad-D/I isq-D/I
    - date_test: str con la fecha de la toma.
    """


    # Asegurarse de que variables y etiquetas coincidan en longitud
    assert len(variables) == len(etiquetas), "Cantidad de variables y etiquetas debe coincidir."

    # Asignar un ángulo a cada etiqueta
    angulos = np.linspace(0, 2 * np.pi, len(etiquetas), endpoint=False)
    angulos = np.append(angulos, angulos[0])
    variables = [float(v) for v in variables]  # Asegurarse de que las variables sean flotantes
    variables = np.append(variables, variables[0])

    # Determinar el valor máximo graficado y ajustar el rango radial
    val_max = max(variables)  # Excluir el último valor duplicado
    range_rad = val_max + 5  # Añadir 5 unidades al valor máximo

    # Crear el gráfico polar
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'projection': 'polar'})

    # Colocar atributos al gráfico polar
    ax.plot(angulos, variables, marker='o', color='b', linewidth=2, linestyle='solid', label='26-03-2025')
    ax.fill(angulos, variables, color='b', alpha=0.25)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=25, x=0.25, ha='center')
    plt.tight_layout()
    #plt.figure(figsize=(8, 8))  # Figura cuadrada de 8x8 pulgadas

    # Colores para los puntos de fuerza máxima
    colores = ['#1f77b4', '#DA70D6', '#8A2BE2', '#85c1e9']

    # Marcar los valores máximos en el gráfico como puntos y añadirlos a la leyenda
    for i, (angulo, valor, color, etiqueta) in enumerate(zip(angulos[:-1], variables[:-1], colores, etiquetas)):
        ax.scatter(angulo, valor, color=color, label=f"{etiqueta}: {valor:.1f} kg", zorder=5)

    # Personalizar el gráfico
    ax.set_theta_offset(np.pi / 2)  # Ajustar la posición inicial del primer eje
    ax.set_theta_direction(-1)  # Cambiar la dirección del eje polar (sentido antihorario)
    ax.set_rlabel_position(120)  # Posición de las etiquetas radiales

    # Ajustar el rango radial
    ax.set_ylim(0, range_rad)  # Establecer el rango radial desde 0 hasta el valor máximo + 5

    # Ocultar las etiquetas de los ángulos
    ax.set_xticks([])  # Eliminar las marcas y etiquetas de los ángulos

    # Colocar etiquetas personalizadas en los ángulos
    for etiqueta, angulo in zip(etiquetas, angulos[:-1]):
        if etiqueta == "Extensores izquierdos":
            ax.text(angulo, range_rad + 2, etiqueta, fontsize=10, ha='center', va='center', rotation=0)
        else:
            rotation = np.degrees(angulo)
            ax.text(angulo, range_rad + 2, etiqueta, fontsize=10, ha='center', va='center', rotation=rotation)

    ax.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1), fontsize=8)

    date_test = date_test.replace("-", "")  # Reemplazar guiones por guiones bajos para el nombre del archivo
    # Guardar el gráfico como PNG y retornarlo
    filename = f"{name.replace(' ', '')}_{date_test}_{type}_polar.png"

    fig.savefig(filename, dpi=300, bbox_inches='tight')  # Guardar con fondo transparente
    plt.close(fig)  # Cerrar la figura para liberar memoria

    # CONTINUAR ask(injection_prompts_system["polar_graph"], injection_prompts_user["polar_graph"].format())

    return filename  # Retornar el nombre del archivo guardado
#    plt.show()  # Mostrar el gráfico (opcional, para depuración)

def polar_graph_comp_cell(name: str, variables: list, etiquetas: list, date_test: str, title: str, type: str) -> str:
    """
    Genera un gráfico polar comparativo de hasta 3 tomas.
    - variables: lista de listas (cada una de estas con 4 valores: caud-d/i, isq-d/i).
    - etiquetas: lista con 4 etiquetas: cuad-D/I isq-D/I
    - date_test: str con la fecha de la última toma.
    """

    # Validación
    assert all(len(v) == len(etiquetas) for v in variables), "Cada toma debe tener la misma cantidad de variables que etiquetas."

    # Ángulos
    n = len(etiquetas)
    angulos = np.linspace(0, 2 * np.pi, n, endpoint=False)
    angulos = np.append(angulos, angulos[0])  # Cierre

    # Determinar rango radial
    val_max = max(max(toma) for toma in variables)
    range_rad = val_max + 5

    # Crear figura
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'projection': 'polar'})

    # Colores para cada toma
    colores = ['#1f77b4', '#2ca02c', '#ff7f0e']  # azul, verde, naranja
    alphas = [0.25, 0.2, 0.2]

    # Etiquetas para leyenda
    fechas = [f"Toma {i+1} - ED:{variables[i][0]} - FD:{variables[i][1]} - EI:{variables[i][2]} - FI:{variables[i][3]}" for i in range(len(variables))]

    # Dibujar cada toma
    for i, (toma, color, alpha, label) in enumerate(zip(variables, colores, alphas, fechas)):
        datos = toma + [toma[0]]  # cerrar el círculo
        ax.plot(angulos, datos, marker='o', color=color, linewidth=2, label=label)
        ax.fill(angulos, datos, color=color, alpha=alpha)

    # Título
    ax.set_title(title, fontsize=14, fontweight='bold', pad=25, x=0.25, ha='center')
    plt.tight_layout()

    # Etiquetas angulares
    for etiqueta, angulo in zip(etiquetas, angulos[:-1]):
        if etiqueta == "Extensores izquierdos":
            ax.text(angulo, range_rad + 2, etiqueta, fontsize=10, ha='center', va='center', rotation=0)
        else:
            rotation = np.degrees(angulo)
            ax.text(angulo, range_rad + 2, etiqueta, fontsize=10, ha='center', va='center', rotation=rotation)

    # Personalización polar
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_rlabel_position(120)
    ax.set_ylim(0, range_rad)
    ax.set_xticks([])

    # Leyenda
    ax.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1), fontsize=8)

    # Exportar
    if hasattr(date_test, 'get'):
        date_test_str = date_test.get().replace("-", "")
    else:
        date_test_str = str(date_test).replace("-", "")

    filename = f"{name.replace(' ', '')}_{date_test_str}_{type}_polar_comp.png"
    fig.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close(fig)

    return filename


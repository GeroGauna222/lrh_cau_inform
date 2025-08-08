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
from src.t_vs_f_graph import time_vs_force_cell_png, time_vs_force_comp_cell_png
from src.model import pop_comments

def time_vs_force_cell_pdf(name: str, vars: List[List[float]], labels: List[str], date_test: str, title: str, tipo: str, window) -> str: # return pdf path


    png_list = time_vs_force_cell_png(name, vars, labels)
    comments_list = [""] * len(png_list)  # Inicializar la lista de comentarios con vacíos
    
    for i, png in enumerate(png_list):
        comments_list[i] = pop_comments(window, png, "Comentarios - Gráfico de Índice vs Fuerza")
    
    # Crear un buffer en memoria para el PDF
    pdf_filename = f"{name.replace(' ', '')}_{tipo}.pdf"

    # Crear el objeto canvas
    c = canvas.Canvas(pdf_filename, pagesize=letter)

    # Configurar contenido
    # Registrar la fuente Saira
    pdfmetrics.registerFont(TTFont('Saira', 'C:\\Users\\gerog\\source\\lrh_cau_inform\\research\\Saira_SemiCondensed-Medium.ttf'))

    # Configurar título
    c.setFont("Saira", 18)
    c.drawCentredString(300, 750, title)

    # Establecer la fuente Saira
    c.setFont("Saira", 12)
    text = c.beginText(50, 700)
    text.setFont("Saira", 12)
    text.setTextOrigin(50, 700)
    text.setLeading(14)
    text.textLines(f"Fecha de prueba: {date_test}\nSujeto: {name}\n\n")

    for i in range(len(png_list)):
        c.setFont("Saira", 12)
        text = c.beginText(50, 700)
        text.setFont("Saira", 12)
        text.setTextOrigin(50, 700)
        text.setLeading(14)
        text.textLines(comments_list[i])
        c.drawText(text)
        x, y = text.getCursor()
        c.drawImage(png_list[i], 70, y - 300 - 10, width=450, height=300)
        c.showPage()

    # Agregar el texto al canvas
    c.drawText(text)

    # Finalizar el PDF
    c.save()

    return pdf_filename

def time_vs_force_comp_cell_pdf(name: str, vars: List[List[List[float]]], labels: List[str], date_test: str, title: str, tipo: str, window) -> str:
    """
    Genera un PDF con gráficos de fuerza vs tiempo comparativos para múltiples tomas.
    - vars: lista de 4 elementos, cada uno con una lista de N curvas (2 o 3).
    - labels: nombres de los 4 grupos musculares.
    - date_test: string o StringVar.
    - window: ventana Tkinter.
    """

    # Generar gráficos PNG comparativos
    png_list = time_vs_force_comp_cell_png(name, vars, labels)  # nueva función que genera los comparativos
    comments_list = [""] * len(png_list)

    for i, png in enumerate(png_list):
        comments_list[i] = pop_comments(window, png, "Comentarios - Comparativo de Índice vs Fuerza")

    # Ruta de salida
    pdf_filename = f"{name.replace(' ', '')}_{tipo}_rev.pdf"

    # Crear canvas
    c = canvas.Canvas(pdf_filename, pagesize=letter)

    # Fuente
    pdfmetrics.registerFont(TTFont('Saira', 'C:\\Users\\gerog\\source\\lrh_cau_inform\\research\\Saira_SemiCondensed-Medium.ttf'))
    c.setFont("Saira", 18)
    c.drawCentredString(300, 750, title)

    # Info inicial
    c.setFont("Saira", 12)
    text = c.beginText(50, 700)
    text.setFont("Saira", 12)
    text.setLeading(14)
    fecha = date_test.get() if hasattr(date_test, 'get') else str(date_test)
    text.textLines(f"Fecha de última prueba: {fecha}\nSujeto: {name}\n\n")
    c.drawText(text)

    # Agregar comentarios + gráficos uno por página
    for i in range(len(png_list)):
        c.setFont("Saira", 12)
        text = c.beginText(50, 700)
        text.setFont("Saira", 12)
        text.setLeading(14)
        text.textLines(comments_list[i])
        c.drawText(text)
        x, y = text.getCursor()
        c.drawImage(png_list[i], 70, y - 310, width=450, height=300)
        c.showPage()

    c.save()
    return pdf_filename

def polar_graph_pdf(image, name: str, date: str, title: str, comments: str) -> str: # return pdf path
    # Crear un buffer en memoria para el PDF
    pdf_filename = f"{name}_polar.pdf"

    # Crear el objeto canvas
    c = canvas.Canvas(pdf_filename, pagesize=letter)

    # Configurar contenido
    # Registrar la fuente Saira
    pdfmetrics.registerFont(TTFont('Saira', 'C:\\Users\\gerog\\source\\lrh_cau_inform\\research\\Saira_SemiCondensed-Medium.ttf'))

    # Configurar título
    c.setFont("Saira", 18)
    c.drawCentredString(300, 750, title)

    c.setFont("Saira", 12)
    text = c.beginText(50, 700)
    text.setFont("Saira", 12)
    text.setTextOrigin(50, 700)
    text.setLeading(14)
    text.textLines(comments)
    c.drawText(text)
    x, y = text.getCursor()
    c.drawImage(image, 70, y - 300 - 10, width=450, height=300)

    # Finalizar el PDF
    c.save()

    return pdf_filename

import pandas as pd
import textwrap
from src.model import ask, pop_edit
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from src.prompts import injection_prompts_user, injection_prompts_system

def process_movility(self, mov: list, pct_name, pct_date, window):
    """Process the movility data and generate a report."""
    # Example processing logic
    if not mov or not pct_name or not pct_date:
        raise ValueError("Movility data, patient name, and date are required.")
    
    response = ask(injection_prompts_system["movility"], injection_prompts_user["movility"].format(mov))
    pop_edit(window=window, text=response, title="Edición de Respuesta Generada")

    # Crear un buffer en memoria para el PDF
    pdf_filename = f"mov_{pct_name}_{pct_date}.pdf"
    create_pdf_str(pdf_filename=pdf_filename, response=response)

def process_mcgill(self, vals: list, pct_name, pct_date, window):
    response = ask(injection_prompts_system["mcgill"], injection_prompts_user["mcgill"].format(vals))

    pop_edit(window=window, text=response, title="Edición de Respuesta Generada")

    # Crear un buffer en memoria para el PDF
    pdf_filename = f"mcgill_{pct_name}_{pct_date}.pdf"
    create_pdf_str(pdf_filename=pdf_filename, response=response)

def process_mcgill_rev1(self, vals1: list, vals2, pct_name, pct_date, window):
    response = ask(injection_prompts_system["mcgillrev1"], injection_prompts_user["mcgillrev1"].format(vals1, vals2))

    pop_edit(window=window, text=response, title="Edición de Respuesta Generada")

    # Crear un buffer en memoria para el PDF
    pdf_filename = f"mcgill_{pct_name}_{pct_date}.pdf"
    create_pdf_str(pdf_filename=pdf_filename, response=response)

def process_mcgill_rev2(self, vals1: list, vals2, vals3, pct_name, pct_date, window):
    response = ask(injection_prompts_system["mcgillrev2"], injection_prompts_user["mcgillrev2"].format(vals1, vals2, vals3))

    pop_edit(window=window, text=response, title="Edición de Respuesta Generada")

    # Crear un buffer en memoria para el PDF
    pdf_filename = f"mcgill_{pct_name}_{pct_date}.pdf"
    create_pdf_str(pdf_filename=pdf_filename, response=response)

def create_pdf_str(self, pdf_filename, response):
    # Crear el objeto canvas
    c = canvas.Canvas(pdf_filename, pagesize=A4)

    # Configurar contenido
    # Registrar la fuente Saira
    pdfmetrics.registerFont(TTFont('Saira', 'Saira_SemiCondensed-Medium.ttf'))

    # Configurar título
    c.setFont("Saira", 18)
    c.drawCentredString(300, 750, "McGill: Análisis y observaciones")
    response_wrapped = ""
    for line in response.split(sep='\n'):
        wrapped_line = textwrap.wrap(line, width=150)
        for line in wrapped_line:
            response_wrapped = response_wrapped + line + '\n'
        response_wrapped += '\n'

    text = c.beginText(40, 700)
    text.setFont(psfontname="Saira", size=8)
    text.setTextOrigin(40, 700)
    text.setLeading(15)
    text.textLines(stuff=response_wrapped)
    # Agregar el texto al canvas
    c.drawText(text)
    c.showPage()
    # Finalizar el PDF
    c.save()
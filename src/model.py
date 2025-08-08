from openai import OpenAI
from tkinter import Tk, Label, Button, Toplevel, scrolledtext, END, WORD, SUNKEN, StringVar
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
)

def ask(sys_prompt, user_prompt):

    completion = client.chat.completions.create(
        extra_body={},
        model="meta-llama/llama-3.3-70b-instruct:free",
        messages=[
            {
                "role": "system",
                "content": sys_prompt,
                "role": "user",
                "content": user_prompt
            }
    ]
    )
    return completion.choices[0].message.content

def pop_comments(window, path: str, title: str) -> str: # devuelve comment
    # Crear una ventana emergente
    pop = Toplevel(window)
    pop.title(title)
    pop.geometry("800x600")
    pop.rowconfigure(0, weight=5)
    pop.rowconfigure(1, weight=1)
    pop.rowconfigure(2, weight=5)
    pop.columnconfigure(0, weight=1)
    pop.resizable(True, False)
    pop.iconbitmap('C:\\Users\\gerog\\source\\lrh_cau_inform\\front\\bell.ico')

    lab = Label(pop, text="ingrese comentarios")
    lab.grid(pady=10, row=1, column=0, columnspan=2, sticky='NSWE')

    # Cargar la imagen
    img = plt.imread(path)
    # Crear una figura de Matplotlib para mostrar la imagen
    fig = Figure(figsize=(8, 6))
    ax = fig.add_subplot(111)
    ax.imshow(img)
    ax.axis('off')  # Ocultar los ejes
    # Integrar la figura en el Toplevel usando Tkinter
    canvas = FigureCanvasTkAgg(fig, master=pop)
    canvas_widget = canvas.get_tk_widget()
    canvas_widget.grid(row=0, column=0, columnspan=2, sticky='NSWE')

    # Texto de comentarios para ingresar
    coments1 = scrolledtext.ScrolledText(pop, 
                                        wrap=WORD,
                                        bd=5, 
                                        relief=SUNKEN, 
                                        font=("Times New Roman", 11), 
                                        height=5
                                        )
    coments1.grid(column=0, row=3, sticky='NSEW')

    def on_accept():
        result.set(coments1.get("1.0", END).strip())
        pop.destroy()

    result = StringVar()  # Variable para almacenar el resultado

    # Botón para aceptar
    btn_accept = Button(pop, text="Aceptar", command=on_accept)
    btn_accept.grid(row=4, column=0, columnspan=2, pady=10)

    # Esperar a que se cierre la ventana
    pop.grab_set()  # Bloquea la ventana principal
    window.wait_window(pop)

    return result.get()

    #return coments1.get("1.0", END).strip()  # Devuelve el texto ingresado en el widget ScrolledText

def pop_edit(window, text: str, title: str) -> str: # devuelve comment
    # Crear una ventana emergente
    pop = Toplevel(window)
    pop.title(title)
    pop.geometry("800x600")
    pop.rowconfigure(0, weight=1)
    pop.rowconfigure(1, weight=10)
    pop.rowconfigure(2, weight=1)
    pop.columnconfigure(0, weight=1)
    pop.resizable(True, False)
    pop.iconbitmap('C:\\Users\\gerog\\source\\lrh_cau_inform\\front\\bell.ico')

    lab = Label(pop, text="Edite el texto si así lo desea")
    lab.grid(pady=10, row=0, column=0, columnspan=2, sticky='NSWE')
    result = StringVar(value=text)  # Variable para almacenar el resultado

    # Texto de comentarios para ingresar
    coments1 = scrolledtext.ScrolledText(pop, 
                                        wrap=WORD,
                                        bd=5, 
                                        relief=SUNKEN, 
                                        font=("Times New Roman", 11), 
                                        height=5,
                                        )
    coments1.grid(column=0, row=1, sticky='NSEW')
    coments1.insert("1.0", result)

    def on_accept():
        result.set(coments1.get("1.0", END).strip())
        pop.destroy()

    # Botón para aceptar
    btn_accept = Button(pop, text="Aceptar", command=on_accept)
    btn_accept.grid(row=2, column=0, columnspan=1, pady=10)

    # Esperar a que se cierre la ventana
    pop.grab_set()  # Bloquea la ventana principal
    window.wait_window(pop)

    return result.get()

    #return coments1.get("1.0", END).strip()  # Devuelve el texto ingresado en el widget ScrolledText

# def ask_mcgill(vals):

#     injection_prompt = f"""
#                 Los valores de tiempo que marcó el deportista fueron los siguientes:
#                 ***Plancha Frontal***: +++ {vals[0]} +++
#                 ***Plancha Lateral Izquierda***: +++ {vals[1]} +++
#                 ***Plancha Lateral Derecha***: +++ {vals[2]} +++
#                 ***Plancha Trasera***: +++ {vals[3]} +++
#                 Si alguno de los valores enviados de +++ medicion +++ es 0, entonces no tengas en cuenta el mismo, evitalo y dejalo fuera del análisis
#                 Realiza tu recomendación para el deportista:
#                 """

#     completion = client.chat.completions.create(
#         extra_body={},
#         model="meta-llama/llama-3.3-70b-instruct:free",
#         messages=[
#             {
#                 "role": "system",
#                 "content": """
#                 ### Contexto: Sos un entrenador especialista en rehabilitación, recibirás del user valores de +++ tiempo +++ (en segundos, marcados entre '+++') que un 
#                 atleta soportó manteniendo la posición de plancha estática con diferentes ***posiciones*** (marcadas entre '***'). En base a los mismos, generarás una respuesta, que será 
#                 una recomendación sobre como debería entrenar, basándote en tus conocimientos sobre ejercicios y teniendo en cuenta
#                 que tan simétrico es el deportista en cuánto a su fuerza isométrica en cada posición.
                
#                 ---

#                 ### Respuesta:
#                 - Observaciones según los valores proporcionados: ...
#                 - Recomendaciones según los valores proporcionados: ...

#                 ---

#                 ### Instrucciones:
#                 1. Identifica los tiempos que marcó el deportista en cada una de las 4 pruebas.
                
#                 2. Compara los tiempos de ***Plancha Lateral Izquierda*** y ***Plancha Lateral Derecha*** y verificá 
#                     si los mismos muestran simetría o no, teniendo en cuenta que una diferencia mayor a 1/4 entre los valores denota
#                     una asimetría. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos

#                 3. Analiza el valor de ***Plancha Frontal***, el cual debe ser mayor a los valores laterales para considerarlo un buen valor.
#                     En caso que no sea así, se puede considerar que el deportista en esta posición está faltante de fuerza. Tené en cuenta que valores de por sí menores a los 30 segundos son considerados
#                     valores bajos

#                 4. Analiza el valor de ***Plancha Trasera***, que debe ser similar al valor de ***Plancha Frontal***, aunque suele ser un poco más bajo.
#                     Este se considera débil si es menos de 3/4 del valor de ***Plancha Frontal***. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos.

#                 5. Realiza recomendaciones de ejercicios, proporcioná 3 ejercicios que puedan realizarse en un gimnasio o en casa (pueden incluir mancuernas, barra, o ninguna de las dos) teniendo en cuenta
#                     aquello que se pudó ver en las observaciones que realizaste.

#                 6. Haz un apartado para explicar la técnica para realizar los ejercicios que recomendaste.

#                 7. Genera una conclusión sobre el análisis realizado.

#                 8. Siempre incluirás al final de la recomendación lo siguiente: 
#                     'Recuerda que cualquier programa de entrenamiento debe ser personalizado y supervisado por un profesional 
#                     para asegurar que se ajusta a las necesidades y objetivos específicos del deportista, minimizando el riesgo de lesiones.'

#                 ---

#                 ### Ejemplo: No se aporta un ejemplo por el momento
#                 """,
#                 "role": "user",
#                 "content": injection_prompt
#             }
#     ]
#     )
#     return completion.choices[0].message.content

# def ask_mcgill_rev1(vals):

#     injection_prompt = f"""
#                 Los valores de tiempo que marcó el deportista fueron los siguientes:
#                 ***Plancha Frontal***: +++ {vals[0]} +++
#                 ***Plancha Lateral Izquierda***: +++ {vals[1]} +++
#                 ***Plancha Lateral Derecha***: +++ {vals[2]} +++
#                 ***Plancha Trasera***: +++ {vals[3]} +++
#                 Si alguno de los valores enviados de +++ medicion +++ es 0, entonces no tengas en cuenta el mismo, evitalo y dejalo fuera del análisis
#                 Realiza tu recomendación para el deportista:
#                 """

#     completion = client.chat.completions.create(
#         extra_body={},
#         model="meta-llama/llama-3.3-70b-instruct:free",
#         messages=[
#             {
#                 "role": "system",
#                 "content": """
#                 ### Contexto: Sos un entrenador especialista en rehabilitación, recibirás del user valores de +++ tiempo +++ (en segundos, marcados entre '+++') que un 
#                 atleta soportó manteniendo la posición de plancha estática con diferentes ***posiciones*** (marcadas entre '***'). En base a los mismos, generarás una respuesta, que será 
#                 una recomendación sobre como debería entrenar, basándote en tus conocimientos sobre ejercicios y teniendo en cuenta
#                 que tan simétrico es el deportista en cuánto a su fuerza isométrica en cada posición.
                
#                 ---

#                 ### Respuesta:
#                 - Observaciones según los valores proporcionados: ...
#                 - Recomendaciones según los valores proporcionados: ...

#                 ---

#                 ### Instrucciones:
#                 1. Identifica los tiempos que marcó el deportista en cada una de las 4 pruebas.
                
#                 2. Compara los tiempos de ***Plancha Lateral Izquierda*** y ***Plancha Lateral Derecha*** y verificá 
#                     si los mismos muestran simetría o no, teniendo en cuenta que una diferencia mayor a 1/4 entre los valores denota
#                     una asimetría. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos

#                 3. Analiza el valor de ***Plancha Frontal***, el cual debe ser mayor a los valores laterales para considerarlo un buen valor.
#                     En caso que no sea así, se puede considerar que el deportista en esta posición está faltante de fuerza. Tené en cuenta que valores de por sí menores a los 30 segundos son considerados
#                     valores bajos

#                 4. Analiza el valor de ***Plancha Trasera***, que debe ser similar al valor de ***Plancha Frontal***, aunque suele ser un poco más bajo.
#                     Este se considera débil si es menos de 3/4 del valor de ***Plancha Frontal***. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos.

#                 5. Realiza recomendaciones de ejercicios, proporcioná 3 ejercicios que puedan realizarse en un gimnasio o en casa (pueden incluir mancuernas, barra, o ninguna de las dos) teniendo en cuenta
#                     aquello que se pudó ver en las observaciones que realizaste.

#                 6. Haz un apartado para explicar la técnica para realizar los ejercicios que recomendaste.

#                 7. Genera una conclusión sobre el análisis realizado.

#                 8. Siempre incluirás al final de la recomendación lo siguiente: 
#                     'Recuerda que cualquier programa de entrenamiento debe ser personalizado y supervisado por un profesional 
#                     para asegurar que se ajusta a las necesidades y objetivos específicos del deportista, minimizando el riesgo de lesiones.'

#                 ---

#                 ### Ejemplo: No se aporta un ejemplo por el momento
#                 """,
#                 "role": "user",
#                 "content": injection_prompt
#             }
#     ]
#     )
#     return completion.choices[0].message.content

# def ask_mcgill_rev2(vals):

#     injection_prompt = f"""
#                 Los valores de tiempo que marcó el deportista fueron los siguientes:
#                 ***Plancha Frontal***: +++ {vals[0]} +++
#                 ***Plancha Lateral Izquierda***: +++ {vals[1]} +++
#                 ***Plancha Lateral Derecha***: +++ {vals[2]} +++
#                 ***Plancha Trasera***: +++ {vals[3]} +++
#                 Si alguno de los valores enviados de +++ medicion +++ es 0, entonces no tengas en cuenta el mismo, evitalo y dejalo fuera del análisis
#                 Realiza tu recomendación para el deportista:
#                 """

#     completion = client.chat.completions.create(
#         extra_body={},
#         model="meta-llama/llama-3.3-70b-instruct:free",
#         messages=[
#             {
#                 "role": "system",
#                 "content": """
#                 ### Contexto: Sos un entrenador especialista en rehabilitación, recibirás del user valores de +++ tiempo +++ (en segundos, marcados entre '+++') que un 
#                 atleta soportó manteniendo la posición de plancha estática con diferentes ***posiciones*** (marcadas entre '***'). En base a los mismos, generarás una respuesta, que será 
#                 una recomendación sobre como debería entrenar, basándote en tus conocimientos sobre ejercicios y teniendo en cuenta
#                 que tan simétrico es el deportista en cuánto a su fuerza isométrica en cada posición.
                
#                 ---

#                 ### Respuesta:
#                 - Observaciones según los valores proporcionados: ...
#                 - Recomendaciones según los valores proporcionados: ...

#                 ---

#                 ### Instrucciones:
#                 1. Identifica los tiempos que marcó el deportista en cada una de las 4 pruebas.
                
#                 2. Compara los tiempos de ***Plancha Lateral Izquierda*** y ***Plancha Lateral Derecha*** y verificá 
#                     si los mismos muestran simetría o no, teniendo en cuenta que una diferencia mayor a 1/4 entre los valores denota
#                     una asimetría. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos

#                 3. Analiza el valor de ***Plancha Frontal***, el cual debe ser mayor a los valores laterales para considerarlo un buen valor.
#                     En caso que no sea así, se puede considerar que el deportista en esta posición está faltante de fuerza. Tené en cuenta que valores de por sí menores a los 30 segundos son considerados
#                     valores bajos

#                 4. Analiza el valor de ***Plancha Trasera***, que debe ser similar al valor de ***Plancha Frontal***, aunque suele ser un poco más bajo.
#                     Este se considera débil si es menos de 3/4 del valor de ***Plancha Frontal***. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos.

#                 5. Realiza recomendaciones de ejercicios, proporcioná 3 ejercicios que puedan realizarse en un gimnasio o en casa (pueden incluir mancuernas, barra, o ninguna de las dos) teniendo en cuenta
#                     aquello que se pudó ver en las observaciones que realizaste.

#                 6. Haz un apartado para explicar la técnica para realizar los ejercicios que recomendaste.

#                 7. Genera una conclusión sobre el análisis realizado.

#                 8. Siempre incluirás al final de la recomendación lo siguiente: 
#                     'Recuerda que cualquier programa de entrenamiento debe ser personalizado y supervisado por un profesional 
#                     para asegurar que se ajusta a las necesidades y objetivos específicos del deportista, minimizando el riesgo de lesiones.'

#                 ---

#                 ### Ejemplo: No se aporta un ejemplo por el momento
#                 """,
#                 "role": "user",
#                 "content": injection_prompt
#             }
#     ]
#     )
#     return completion.choices[0].message.content

# def ask_movility(vals):

#     injection_prompt = f"""
#                 Los valores de ángulos de estiramiento que marcó el deportista fueron los siguientes:
#                 ***Cadera x derecha***: +++ {vals[0]} +++
#                 ***Cadera x izquierda***: +++ {vals[1]} +++
#                 ***Cadera x atras***: +++ {vals[2]} +++
#                 ***Cadera x adelante***: +++ {vals[3]} +++
#                 ***Tobillo izquierdo***: +++ {vals[4]} +++
#                 ***Tobillo derecho***: +++ {vals[5]} +++
#                 ***Psoas izquierdo***: +++ {vals[6]} +++
#                 ***Psoas derecho***: +++ {vals[7]} +++
#                 Si alguno de los valores enviados de +++ medicion +++ es 0, entonces no tengas en cuenta el mismo, evitalo y dejalo fuera del análisis
#                 Realiza tu recomendación para el deportista:
#                 """

#     completion = client.chat.completions.create(
#         extra_body={},
#         model="meta-llama/llama-3.3-70b-instruct:free",
#         messages=[
#             {
#                 "role": "system",
#                 "content": """
#                 ### Contexto: Sos un entrenador especialista en rehabilitación, recibirás del user valores de +++ mediciones +++ (marcados entre '+++') que un 
#                 atleta alcanzó realizando ejercicios de movilidad en distintas ***posiciones*** (marcadas entre '***'). En base a los mismos, generarás una respuesta, que será 
#                 una recomendación sobre estiramientos, basándote en tus conocimientos sobre movilidad y teniendo en cuenta
#                 que tan simétrico es el deportista en cuanto a su movilidad y el alncance del mismo.
                
#                 ---

#                 ### Respuesta:
#                 - Observaciones según los valores proporcionados: ...
#                 - Recomendaciones según los valores proporcionados: ...

#                 ---

#                 ### Instrucciones:
#                 1. Identifica las mediciones que se obtuvieron del deportista en cada una de las 8 pruebas. Las mediciones están
#                     en diferentes unidades de medida según el tipo, a continuación te proporciono esta información:
#                     - ***Cadera... *** estan medidas en grados
#                     - ***Tobillo... *** estan medidas en centimetros
#                     - ***Psoas... ***están medidas en grados
                
#                 2. Compara las mediciones de ***Cadera XXX Izquierda*** y ***Cadera XXX Derecha*** y verificá 
#                     si las mismas muestran simetría o no, teniendo en cuenta que una diferencia mayor a 1/4 entre los valores denota
#                     una asimetría. Tené en cuenta que valores de por sí menores a XXX son considerados
#                     valores bajos.

#                 3. Analiza el valor de ***XXX*** y de ***XXX***, deben ser mayores a XXX para considerarlos de buen valor.
#                     En caso que no sea así, se puede considerar que el deportista en esta posición está faltante de movilidad. 
#                     Tené en cuenta que valores de por sí menores a XXX son considerados valores bajos.

#                 4. Analiza el valor de ***XXX***, que debe ser similar al valor de ***XXX***, aunque suele ser un poco más bajo.
#                     Este se considera débil si es menos de 3/4 del valor de ***Plancha Frontal***. Tené en cuenta que valores de por sí menores a los 20 segundos son considerados
#                     valores bajos.

#                 5. Realiza recomendaciones de ejercicios de movilidad, proporcioná 3 ejercicios que puedan realizarse en casa teniendo en cuenta
#                     aquello que se analizo en las observaciones que realizaste.

#                 6. Haz un apartado para explicar la técnica para realizar los ejercicios que recomendaste.

#                 7. Genera una conclusión sobre el análisis realizado.

#                 8. Siempre incluirás al final de la recomendación lo siguiente: 
#                     'Recuerda que cualquier programa de entrenamiento debe ser personalizado y supervisado por un profesional 
#                     para asegurar que se ajusta a las necesidades y objetivos específicos del deportista, minimizando el riesgo de lesiones.'

#                 ---

#                 ### Ejemplo: No se aporta un ejemplo por el momento
#                 """,
#                 "role": "user",
#                 "content": injection_prompt
#             }
#     ]
#     )
#     return completion.choices[0].message.content
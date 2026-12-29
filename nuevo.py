import customtkinter as ctk
import fitz # Importa la librería PyMuPDF para trabajar con archivos PDF.
import re # Importa la librería 're' para usar expresiones regulares.
import tkinter as tk # Importa la librería Tkinter para crear la interfaz gráfica.
from tkinter import filedialog, messagebox, simpledialog, ttk # Importa módulos específicos de Tkinter.
from PIL import Image, ImageTk, ImageOps # Importa módulos de la librería PIL (Pillow) para manipular imágenes.
from docx import Document # Importa la clase Document de python-docx para trabajar con archivos de Word.
import os # Importa la librería 'os' para interactuar con el sistema operativo.
import sys # Importa la librería 'sys' para interactuar con el entorno de Python.
from datetime import datetime # Importa la clase datetime para manejar fechas y horas.
import webbrowser # Importa la librería webbrowser para abrir URL's en el navegador.
from tkinter import font # Importa la clase font para trabajar con fuentes en Tkinter.
import time
from tkinter import ttk
from customtkinter import CTkLabel, CTkImage
from customtkinter import CTkTextbox
from textwrap import dedent
from html import unescape
import textwrap
from cryptography import x509
from cryptography.hazmat.backends import default_backend
import re
import random
from tkinter import messagebox
import json
from PIL import ImageGrab
from PIL import Image
from PIL import ImageTk
import tempfile
import requests
import urllib3
from datetime import timedelta
from cryptography.fernet import Fernet

CLAVE = b"sZ4qbaAGKU6lg6jUixswcdcXcyJL5QVLkH-9E__82S4="

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

tooltip_label = None
ventana_entrenamiento = None

def obtener_credenciales():

    fernet = Fernet(CLAVE)

    with open(
        r"C:\CYGNUS\credenciales.dat",
        "rb"
    ) as archivo:

        datos_cifrados = archivo.read()

    datos_descifrados = (
        fernet.decrypt(datos_cifrados)
        .decode("utf-8")
    )

    usuario, password = datos_descifrados.split(
        "|",
        1
    )

    return usuario, password


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
# Ruta de la imagen/logo

# Correos adicionales fijos (Additional contacts)
CC_EMAILS_PREDEFINIDOS = [
    "dlgamboa@bancolombia.com.co",
    "LIDERES_GIOTI@bancolombia.com.co",
    "cgmmed@bancolombia.com.co",
    "Cloud_GIOTI@bancolombia.com.co"
]



def obtener_ruta_recurso(nombre_archivo):
    """
    Obtiene la ruta de un recurso empaquetado por PyInstaller o en desarrollo.
    
    Esta función verifica si el programa se está ejecutando como un ejecutable
    de PyInstaller. Si es así, busca el archivo en el directorio temporal _MEIPASS.
    De lo contrario, lo busca en el mismo directorio del script.
    """
    if hasattr(sys, '_MEIPASS'): # Verifica si el programa fue empaquetado.
        return os.path.join(sys._MEIPASS, nombre_archivo) # Retorna la ruta en el entorno de PyInstaller.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre_archivo) # Retorna la ruta en el entorno de desarrollo.


def copiar_comando(texto, parent=None):
    """
    Copia 'texto' al portapapeles (Windows/Linux/macOS) y muestra un aviso.
    parent: ventana padre opcional para modal.
    """
    try:
        root.clipboard_clear()
        root.clipboard_append(texto)
        # Forzar actualización del portapapeles:
        root.update_idletasks()  # o root.update()
        messagebox.showinfo("Copiado", "El comando ha sido copiado al portapapeles.", parent=parent or root)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo copiar al portapapeles:\n{e}", parent=parent or root)


# Ruta de la imagen/logo
ruta_logo = obtener_ruta_recurso("cygnusCARGA.png")

def mostrar_ventana_carga():
    ventana_carga = ctk.CTk(fg_color="#000000")
    ventana_carga.title("By Pinky")
    ventana_carga.geometry("235x240")
    ventana_carga.resizable(False, False)

    # Texto principal
    label_texto = ctk.CTkLabel(
        ventana_carga,
        text="APP CYGNUS",


        font=("Comic Sans MS", 19, "bold"), fg_color="#000000",
        anchor="center",
        justify="center"
    )
    label_texto.pack(pady=(13, 5))  # Más espacio arriba # antes era (10, 5)


    # Versión en la esquina superior derecha
    label_version = ctk.CTkLabel(ventana_carga, text="v9.5", font=("Comic Sans MS", 12))
    label_version.place(relx=0.95, rely=0.05, anchor="ne")
        # Imagen/logo

    if os.path.exists(ruta_logo):
        img = Image.open(ruta_logo)
        img = img.resize((100, 100), Image.Resampling.LANCZOS)

        # Crear imagen compatible con CTk
        img_ctk = CTkImage(light_image=img, dark_image=img, size=(100, 100))

        # Usar CTkLabel en lugar de ctk.CTkLabel
        label_img = CTkLabel(ventana_carga, image=img_ctk, text="", fg_color="black")
        label_img.pack(pady=(5, 5))


    # Texto dinámico
    label_dinamico = ctk.CTkLabel(ventana_carga, text="Inicializando módulos...", font=("Arial", 11))
    label_dinamico.pack(pady=(5, 5))

    # Barra de progreso
    frame_progress = ctk.CTkFrame(ventana_carga, fg_color="black")
    frame_progress.pack(pady=(5, 5))
    progress = ttk.Progressbar(frame_progress, orient="horizontal", length=200, mode="determinate")
    progress.pack(pady=(5, 5))
    progress["maximum"] = 100
    progress["value"] = 0

    # Simulación de llenado progresivo con mensajes
    for i in range(101):
        progress["value"] = i

        if i == 30:
            label_dinamico.configure(text="Cargando recursos...")
        elif i == 60:
            label_dinamico.configure(text="Configurando entorno...")
        elif i == 80:
            label_dinamico.configure(text="Iniciando")

        ventana_carga.update()
        time.sleep(0.05)  # Ajusta la velocidad de llenado

    ventana_carga.destroy()

# Ejecutar antes de iniciar la app principal
mostrar_ventana_carga()


# Lista para almacenar las referencias de las ventanas secundarias
ventanas_hijas = []

# --- CONFIGURACIÓN GLOBAL DE BOTONES y VENTANAS---
# Define una variable para la altura uniforme de los botones
BUTTON_HEIGHT = 20
# Define el tamaño para las ventanas secundarias
VENTANA_SECUNDARIA_ANCHO = 220
VENTANA_SECUNDARIA_ALTO = 460

# Configurar salida estándar para UTF-8 en Windows
# sys.stdout.reconfigure(encoding='utf-8')



PIPELINE_BUTTON_WIDTH = 70
PIPELINE_BUTTON_FONT = ("Arial", 11, "bold")
PIPELINE_BUTTON_RADIUS = 10


# Lista para almacenar los contactos de cada pestaña
contactos_por_pestana = {
    "Principal": [],
    "Telefonos": [],
    "Generador": []
}


def limpiar_texto(texto):
    """
    Limpia caracteres problemáticos en el texto extraído del PDF.
    
    Reemplaza caracteres especiales o no deseados, a menudo generados por la extracción
    de texto de PDFs, y se asegura de que el texto sea compatible con UTF-8.
    """
    reemplazos = {'�': '', '\ue603': '', '\ue616': '', '\ue657': '', '\ue643': '', '\ue6a1': '', '\ue688': ''}
    for viejo, nuevo in reemplazos.items():
        texto = texto.replace(viejo, nuevo) # Itera sobre el diccionario y reemplaza los caracteres.
    return texto.encode('utf-8', 'ignore').decode('utf-8') # Codifica y decodifica para limpiar caracteres problemáticos.

def extraer_texto_pdf(pdf_path):
    """
    Extrae todo el texto del PDF y lo devuelve como una sola cadena.
    
    Abre el archivo PDF, itera a través de cada página para extraer su texto,
    elimina los saltos de línea y concatena todo en una sola cadena.
    """
    doc = fitz.open(pdf_path) # Abre el documento PDF.
    texto_completo = " ".join([pagina.get_text("text", flags=fitz.TEXT_PRESERVE_LIGATURES).replace("\n", " ") for pagina in doc]) # Extrae el texto de cada página y lo une en una sola cadena.
    return limpiar_texto(texto_completo) # Llama a la función limpiar_texto para procesar el texto extraído.

def extraer_datos(texto_completo):
    """
    Extrae todos los datos clave del documento utilizando expresiones regulares.
    
    Define un diccionario de patrones de expresiones regulares para cada dato
    que se desea extraer y luego busca esas coincidencias en el texto completo
    del PDF.
    """
    patrones = {
        "ID del evento": r"(CRQ\d+)", # Expresión regular para el ID del evento.
        "Título": r"CRQ\d+ Template\s*(.*?)\s*Nivel de riesgo", # Patrón para el título.
        "Fecha de creación": r"Fecha de creación.*?(\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2})", # Patrón para la fecha de creación.
        "Departamento": r"Departamento\s*(.*?)\s*FACT", # Patrón para el departamento.
        "Solicitado por": r"Cliente*([A-ZÁÉÍÓÚÑ ]+)\b", # Patrón para el solicitante.
        "Correo": r"([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})", # Patrón para el correo electrónico.
        "Manager del cambio": r"Gestor de cambios*([A-ZÁÉÍÓÚÑ ]+)\b", # Patrón para el gestor de cambios.
        "Fechas programadas": r"Fechas programadas*(\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2})\s*(\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2})", # Patrón para las fechas programadas.
        "Nombre EVC": r"1\. Nombre EVC:\s*(.*?)\s*2\.", # Patrón para el nombre EVC.
        "Nombre Aplicación Banco": r"2\. Nombre Aplicación Banco:\s*(.*?)\s*3\.", # Patrón para el nombre de la aplicación.
        "Servicio en AWS": r"3\. Servicio en AWS:\s*(.*?)\s*4\.", # Patrón para el servicio en AWS.
        "Cuenta AWS": r"4\. Cuenta AWS:\s*(.*?)\s*5\.", # Patrón para la cuenta de AWS.
        "Recursos en AWS": r"5\. Nombre del Recurso en AWS:\s*(.*?)\s*6\.", # Patrón para los recursos en AWS.
        "Acción y/o Requerimiento": r"6\. Acción y/o Requerimiento:\s*(.*?)\s*7\.", # Patrón para la acción o requerimiento.
        "Justificación": r"7\. Justificación:\s*(.*?)\s*8\.", # Patrón para la justificación.
        "Remediación": r"8\. Remediación.*?:\s*(.*?)\s*9\.", # Patrón para la remediación.
        "Tipo IaC": r"9\. Tipo IaC\s*\(.*?\):\s*([\w\s]+?)\s*(?=10\.)", # Patrón para el tipo de IaC.
        "Analista para Contactar": r"10\. Analista para Contactar:\s*(.*?)\s*11\.", # Patrón para el analista de contacto.
        "Celular Contacto": r"11\. Celular Contacto:\s*([\d\s\+\-]+)" # Patrón para el celular de contacto.
    }
    
    datos_extraidos = {campo: "No encontrado" for campo in patrones} # Inicializa el diccionario de resultados.
    for campo, patron in patrones.items(): # Itera sobre los patrones.
        coincidencia = re.search(patron, texto_completo, re.MULTILINE | re.DOTALL) # Busca el patrón en el texto.
        if coincidencia:
            if campo == "Fechas programadas" and len(coincidencia.groups()) > 1: # Caso especial para fechas programadas.
                datos_extraidos[campo] = f"{coincidencia.group(1)} - {coincidencia.group(2)}" # Formatea las dos fechas.
            else:
                datos_extraidos[campo] = coincidencia.group(1).strip() # Asigna el valor extraído y elimina espacios en blanco.
    return datos_extraidos

def iniciar_proceso():
    """
    Ejecuta la selección de PDF, extrae datos y genera el documento.
    
    Esta función abre un diálogo para seleccionar un archivo PDF, extrae su texto,
    luego extrae los datos clave y, finalmente, abre un diálogo para guardar
    un archivo de Word generado con la plantilla.
    """
    ruta_pdf = filedialog.askopenfilename(filetypes=[("Archivos PDF", "*.pdf")]) # Abre un diálogo para seleccionar un archivo.

    if not ruta_pdf:
        messagebox.showwarning("Aviso", "No seleccionaste un PDF.") # Muestra un aviso si no se selecciona un archivo.
        return

    texto_completo = extraer_texto_pdf(ruta_pdf) # Extrae el texto del PDF.
    datos_completos = extraer_datos(texto_completo) # Extrae los datos clave del texto.

    plantilla_path = obtener_ruta_recurso("Plantilla CYGNUS CRQ.docx") # Obtiene la ruta de la plantilla.

    if not os.path.exists(plantilla_path):
        messagebox.showerror("Error", f"No se encontró la plantilla en {plantilla_path}") # Muestra un error si la plantilla no existe.
        return

    nombre_pdf = os.path.splitext(os.path.basename(ruta_pdf))[0] # Obtiene el nombre del archivo PDF sin la extensión.
    datos_completos["Fecha de Proceso"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Añade la fecha de proceso.

    salida_path = filedialog.asksaveasfilename(
        initialfile=f"{nombre_pdf}.docx",
        defaultextension=".docx",
        filetypes=[("Archivos Word", "*.docx")],
        title="Guardar documento Word"
    ) # Abre un diálogo para guardar el archivo de Word.

    if not salida_path:
        messagebox.showwarning("Aviso", "No se guardó el documento.") # Muestra un aviso si el usuario cancela el guardado.
        return

    if salida_path:
        llenar_plantilla(datos_completos, plantilla_path, salida_path) # Llama a la función para llenar la plantilla.

def generar_evento_incidente():
    """
    Crea un Word con la plantilla de evento/incidente con la fecha actual y el nombre del archivo.
    
    Esta función localiza la plantilla de evento/incidente, genera un nombre de archivo
    basado en la fecha y la hora, y abre un diálogo para guardar el documento.
    """
    plantilla_path = obtener_ruta_recurso("Plantilla CYGNUS EVENTO-INCIDENTE.docx") # Obtiene la ruta de la plantilla de evento.

    if not os.path.exists(plantilla_path):
        messagebox.showerror("Error", f"No se encontró la plantilla en {plantilla_path}") # Muestra un error si la plantilla no existe.
        return

    fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Obtiene la fecha y hora actuales.
    nombre_archivo = f"Evento_Incidente_{datetime.now().strftime('%d-%m-%Y_%H_%M_%S')}.docx" # Genera un nombre de archivo único.

    salida_path = filedialog.asksaveasfilename(
        initialfile=nombre_archivo,
        defaultextension=".docx",
        filetypes=[("Archivos Word", "*.docx")],
        title="Guardar documento Word"
    ) # Abre un diálogo para guardar el archivo.

    if not salida_path:
        messagebox.showwarning("Aviso", "No se guardó el documento.") # Muestra un aviso si el usuario cancela el guardado.
        return

    id_evento_incidente = os.path.splitext(os.path.basename(salida_path))[0] # Obtiene el ID del archivo.
    datos = {
        "Fecha de Proceso": fecha_actual,
        "ID del EVENTO/INCIDENTE": id_evento_incidente
    } # Crea un diccionario con los datos a llenar.
    llenar_plantilla(datos, plantilla_path, salida_path) # Llama a la función para llenar la plantilla.

# Esta es la función corregida.
def generar_respuesta_ciber():
    id_ingresado = simpledialog.askstring("ID de la CRQ", "Ingresa el ID de la CRQ o ID que corresponda:", parent=root)
    if id_ingresado:
        frase = f"Se realizan validaciones en dicho recurso mediante la solicitud con ID: {id_ingresado}"
        root.clipboard_clear()
        root.clipboard_append(frase)
        root.update()
        messagebox.showinfo("CIBER", "✅ Respuesta generada y copiada al portapapeles.")
    else:
        messagebox.showwarning("Aviso", "No se ingresó ningún ID. No se copió nada al portapapeles.")



crq_formateadas = ""
txt_crq = None
imagenes_incidentes = []
lbl_archivo_actual = None
txt_incidentes_global = None
txt_habilitadores_global = None
txt_temas_global = None
txt_pruebas_global = None
label_fecha = None
evidencias_guardadas = []
turno_var_global = None



def cargar_csv_crq():

    global crq_formateadas
    global txt_crq

    archivo = filedialog.askopenfilename(
        title="Seleccionar CSV",
        filetypes=[("Archivos CSV", "*.csv")]
    )

    if not archivo:
        return

    try:

        import csv
        from datetime import datetime

        registros = []

        with open(
            archivo,
            "r",
            encoding="utf-8-sig",
            errors="replace"
        ) as csvfile:

            reader = csv.DictReader(csvfile)

            print("Columnas:", reader.fieldnames)

            for fila in reader:

                def corregir(texto):
                    texto = "" if texto is None else str(texto).strip()
                    return texto if texto else "Sin datos/Vacío"



                id_crq = corregir(fila.get("ID_CRQ"))
                estado_crq = corregir(fila.get("Estado_CRQ"))

                id_tarea = corregir(fila.get("ID_Tarea"))
                estado_tarea = corregir(fila.get("Estado_Tarea"))

                traduccion_crq = {
                    "Draft": "Borrador",
                    "Request For Authorization": "Solicitud de autorización",
                    "Request For Change": "Solicitud de cambio",
                    "Planning In Progress": "Planificación en progreso",
                    "Scheduled For Approval": "Programado para aprobación",
                    "Scheduled": "Programado",
                    "Implementation In Progress": "Implementación en progreso",
                    "Pending": "Pendiente",
                    "Rejected": "Rechazado",
                    "Completed": "Terminado",
                    "Closed": "Cerrado",
                    "Cancelled": "Cancelado"
                }

                traduccion_tarea = {
                    "Assigned": "Asignado",
                    "Pending": "Pendiente",
                    "Staged": "Por fases",
                    "Work In Progress": "Trabajo en curso",
                    "Completed": "Terminado",
                    "Closed": "Cerrado",
                    "Cancelled": "Cancelado"
                }

                estado_crq = traduccion_crq.get(estado_crq, estado_crq)
                estado_tarea = traduccion_tarea.get(estado_tarea, estado_tarea)

                titulo = corregir(fila.get("Titulo"))
                promotor = corregir(fila.get("Promotor"))
                celular = corregir(fila.get("Celular_Contacto"))

                fecha_inicio = corregir(fila.get("Fecha_Inicio"))
                fecha_fin = corregir(fila.get("Fecha_Fin"))

                bloque = (
                    f"{id_crq} - {estado_crq} - "
                    f"{id_tarea} - {estado_tarea} - "
                    f"{titulo}\n"
                    f"- Promotor: {promotor}\n"
                    f"- Celular: {celular}\n"
                    f"{fecha_inicio}\n"
                    f"{fecha_fin}\n"
                    f"{'-' * 100}"
                )

                try:
                    fecha_orden = datetime.strptime(
                        fecha_inicio.strip(),
                        "%d/%m/%Y, %I:%M:%S %p"
                    )
                except:
                    fecha_orden = datetime.min.replace(
                        tzinfo=datetime.now().astimezone().tzinfo
                    )

                registros.append(
                    (
                        fecha_orden,
                        bloque
                    )
                )

            registros.sort(key=lambda x: x[0])

            crq_formateadas = (
                f"{'-' * 100}\n" +
                "\n".join(
                    bloque for _, bloque in registros
                )
            )

        txt_crq.delete("1.0", "end")
        txt_crq.insert("1.0", crq_formateadas)

        messagebox.showinfo(
            "CSV",
            f"Se cargaron {len(registros)} registros correctamente."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"No fue posible procesar el archivo.\n\n{e}"
        )


def agregar_evidencia():

    global widget_activo

    if widget_activo is None:

        messagebox.showwarning(
            "Evidencias",
            "Primero haga clic dentro de un cuadro de texto."
        )
        return

    ventana = ctk.CTkToplevel()

    ventana.title("AGREGAR EVIDENCIA")

    ventana.geometry("1000x800")

    ventana.resizable(
        True,
        True
    )


    lbl_imagen = ctk.CTkLabel(
        ventana,
        text="COPIE UNA IMAGEN Y PRESIONE PEGAR"
    )

    lbl_imagen.pack(
        pady=(15, 5)
    )

    frame_botones = ctk.CTkFrame(
        ventana,
        fg_color="transparent"
    )

    frame_botones.pack(
        pady=(5, 10)
    )

    btn_pegar = ctk.CTkButton(
        frame_botones,
        text="PEGAR IMAGEN"
    )
    
    btn_pegar.pack(
        side="left",
        padx=10
    )
    

    contador_imagenes = ctk.CTkLabel(
        ventana,
        text="Imágenes cargadas: 0"
    )

    contador_imagenes.pack(
        pady=(0, 10)
    )

    frame_imagenes = ctk.CTkScrollableFrame(
        ventana,
        width=700,
        height=450
    )

    frame_imagenes.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    evidencias_actuales = []
    
    posicion_cursor = widget_activo.index(
        "insert"
    )

    def pegar_imagen():

        imagen = ImageGrab.grabclipboard()

        if imagen is None:

            messagebox.showwarning(
                "Imagen",
                "No se encontró una imagen en el portapapeles."
            )
            return

        imagen_original = imagen.copy()

        imagen_miniatura = imagen.copy()

        imagen_miniatura.thumbnail(
            (180, 180)
        )

        foto = ImageTk.PhotoImage(
            imagen_miniatura
        )

        frame_img = ctk.CTkFrame(
            frame_imagenes
        )

        indice = len(evidencias_actuales)

        fila = indice // 3
        columna = indice % 3

        frame_img.grid(
            row=fila,
            column=columna,
            padx=10,
            pady=10,
            sticky="n"
        )

        lbl_img = ctk.CTkLabel(
            frame_img,
            text="",
            image=foto
        )

        lbl_img.pack(
            pady=10
        )

        lbl_texto = ctk.CTkLabel(
            frame_img,
            text="Descripción:"
        )

        lbl_texto.pack(
            pady=(5, 0)
        )
        
        txt_imagen = ctk.CTkTextbox(
            frame_img,
            width=250,
            height=80
        )

        txt_imagen.pack(
            padx=10,
            pady=5
        )

        evidencias_actuales.append(
            {
                "imagen": imagen_original,
                "descripcion_widget": txt_imagen
            }
        )

        lbl_img.image = foto
        

        def eliminar_imagen():
        
            frame_img.destroy()

            for item in evidencias_actuales[:]:
            
                if item["imagen"] == imagen:
                
                    evidencias_actuales.remove(item)

                    break
                
            contador_imagenes.configure(
                text=f"Imágenes cargadas: {len(evidencias_actuales)}"
            )

        btn_borrar = ctk.CTkButton(
            frame_img,
            text="ELIMINAR",
            width=120,
            fg_color="red",
            command=eliminar_imagen
        )

        btn_borrar.pack(
            pady=(0, 10)
        )

        contador_imagenes.configure(
            text=f"Imágenes cargadas: {len(evidencias_actuales)}"
        )

    btn_pegar.configure(
        command=pegar_imagen
    )

    def guardar_evidencia():

        global evidencias_guardadas


        if not evidencias_actuales:

            messagebox.showwarning(
                "Evidencia",
                "Debe agregar al menos una imagen."
            )
            return

        evidencias = []

        for item in evidencias_actuales:

            descripcion = item["descripcion_widget"].get(
                "1.0",
                "end"
            ).strip()

            evidencias.append(
                {
                    "descripcion": descripcion,
                    "imagen": item["imagen"]
                }
            )

        evidencias_guardadas.append(
            {
                "widget": widget_activo,
                "posicion": posicion_cursor,
                "evidencias": evidencias
            }
        )

        
        widget_activo.insert(
            posicion_cursor,
            "\n\n[EVIDENCIA ADJUNTA]\n\n"
        )


        try:
            print(widget_activo.get("1.0", "end"))
        except:
            pass
        

        messagebox.showinfo(
            "Evidencia",
            "Evidencia guardada correctamente."
        )

        ventana.destroy()

    btn_guardar_evidencia = ctk.CTkButton(
        frame_botones,
        text="GUARDAR EVIDENCIA",
        fg_color="green",
        command=guardar_evidencia
    )

    btn_guardar_evidencia.pack(
        side="left",
        padx=10
    )

def crear_nueva_entrega():

    global ruta_entrega_actual
    global ruta_json_actual
    global lbl_archivo_actual
    global evidencias_guardadas

    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_COLOR_INDEX
    from datetime import datetime

    documento = Document()

    styles = documento.styles
    styles["Normal"].font.name = "Calibri"
    styles["Normal"].font.size = Pt(11)

    fecha_actual = datetime.now()

    meses = {
        1: "Enero",
        2: "Febrero",
        3: "Marzo",
        4: "Abril",
        5: "Mayo",
        6: "Junio",
        7: "Julio",
        8: "Agosto",
        9: "Septiembre",
        10: "Octubre",
        11: "Noviembre",
        12: "Diciembre"
    }

    fecha_texto = (
        f"{fecha_actual.day} de "
        f"{meses[fecha_actual.month]} del "
        f"{fecha_actual.year}"
    )

    def titulo_plantilla(texto):

        p = documento.add_paragraph()

        run = p.add_run(texto)

        run.bold = True
        run.font.highlight_color = WD_COLOR_INDEX.RED
        run.font.name = "Calibri"
        run.font.size = Pt(11)

    titulo_plantilla("FECHA:")

    documento.add_paragraph(
        fecha_texto
    )

    if turno_var_global is not None:
        valor_turno = turno_var_global.get()
    else:
        valor_turno = ""

    titulo_plantilla("TURNO:")

    documento.add_paragraph(
        valor_turno
    )

    titulo_plantilla("INCIDENTES // EVENTOS:")
    documento.add_paragraph()

    titulo_plantilla("PETICIONES DE CAMBIO PENDIENTES:")
    documento.add_paragraph()

    titulo_plantilla("HABILITADORES:")
    documento.add_paragraph()

    titulo_plantilla("TEMAS INFORMATIVOS:")
    documento.add_paragraph()

    titulo_plantilla("PROXIMAS PRUEBAS DE CONTINUIDAD:")
    documento.add_paragraph()

    nombre_archivo = (
        "ENTREGA_"
        + fecha_actual.strftime("%d_%m_%Y")
        + ".docx"
    )

    ruta_entrega_actual = filedialog.asksaveasfilename(
        initialfile=nombre_archivo,
        defaultextension=".docx",
        filetypes=[("Word", "*.docx")]
    )

    if not ruta_entrega_actual:
        return

    print("Ruta:", ruta_entrega_actual)
    print("Guardando Word...")

    print("Cantidad evidencias:", len(evidencias_guardadas))
    documento.save(ruta_entrega_actual)

    lbl_archivo_actual.configure(
        text=f"ARCHIVO ACTUAL:\n{ruta_entrega_actual}"
    )

    ruta_json_actual = (
        os.path.splitext(
            ruta_entrega_actual
        )[0]
        + ".json"
    )

    with open(
        ruta_json_actual,
        "w",
        encoding="utf-8"
    ) as archivo:

        json.dump(
            {},
            archivo,
            ensure_ascii=False
        )

    print("Word guardado correctamente")

    messagebox.showinfo(
        "Entrega",
        "Plantilla creada correctamente."
    )
    
def guardar_cambios():
    
    def procesar_texto_con_evidencias(texto, widget):
    
        evidencias_widget = []
    
        for evidencia in evidencias_guardadas:
        
            if evidencia["widget"] == widget:
            
                evidencias_widget.extend(
                    evidencia["evidencias"]
                )
    
        indice_evidencia = 0
    
        for linea in texto.splitlines():
        
            if "[EVIDENCIA ADJUNTA]" in linea:
            
                if indice_evidencia < len(evidencias_widget):
                
                    for item in evidencia["evidencias"]:
                    
                        descripcion = item["descripcion"]

                        if descripcion:
                            documento.add_paragraph(descripcion)

                        imagen = item["imagen"]

                        archivo_temp = tempfile.NamedTemporaryFile(
                            delete=False,
                            suffix=".png"
                        )

                        ruta_imagen = archivo_temp.name

                        archivo_temp.close()

                        imagen.save(ruta_imagen)

                        documento.add_picture(
                            ruta_imagen,
                            width=Inches(4)
                        )

                        documento.add_paragraph("")

                    indice_evidencia += 1
    
            else:
            
                documento.add_paragraph(linea)

    global ruta_entrega_actual
    global ruta_json_actual
    global evidencias_guardadas

    if not ruta_entrega_actual:

        messagebox.showerror(
            "Error",
            "Primero cree o abra una entrega."
        )
        return

    try:

        from docx import Document
        from docx.enum.text import WD_COLOR_INDEX
        from docx.shared import Pt, Inches

        documento = Document()

        styles = documento.styles
        styles["Normal"].font.name = "Calibri"
        styles["Normal"].font.size = Pt(11)

        styles["Normal"].paragraph_format.space_after = Pt(0)
        styles["Normal"].paragraph_format.space_before = Pt(0)

        def titulo(texto):

            p = documento.add_paragraph()

            run = p.add_run(texto)

            run.bold = True
            run.font.highlight_color = WD_COLOR_INDEX.RED
            run.font.name = "Calibri"
            run.font.size = Pt(11)

        fecha = label_fecha.cget("text")

        turno = turno_var_global.get()

        incidentes = txt_incidentes_global.get(
            "1.0",
            "end"
        ).strip()

        crq = txt_crq.get(
            "1.0",
            "end"
        ).strip()

        habilitadores = txt_habilitadores_global.get(
            "1.0",
            "end"
        ).strip()

        temas = txt_temas_global.get(
            "1.0",
            "end"
        ).strip()

        pruebas = txt_pruebas_global.get(
            "1.0",
            "end"
        ).strip()

        print("Cantidad evidencias:", len(evidencias_guardadas))

        titulo("FECHA:")
        documento.add_paragraph(
            fecha if fecha else "N/A"
        )

        titulo("TURNO:")
        documento.add_paragraph(
            turno if turno else "N/A"
        )

        titulo("INCIDENTES // EVENTOS:")

        if incidentes:
            procesar_texto_con_evidencias(
                incidentes,
                txt_incidentes_global
            )
        else:
            documento.add_paragraph("N/A")

        titulo("PETICIONES DE CAMBIO PENDIENTES:")
        
        if crq:
            procesar_texto_con_evidencias(
                crq,
                txt_crq
            )
        else:
            documento.add_paragraph("N/A")

        titulo("HABILITADORES:")
        
        if habilitadores:
            procesar_texto_con_evidencias(
                habilitadores,
                txt_habilitadores_global
            )
        else:
            documento.add_paragraph("N/A")

        titulo("TEMAS INFORMATIVOS:")
        
        if temas:
            procesar_texto_con_evidencias(
                temas,
                txt_temas_global
            )
        else:
            documento.add_paragraph("N/A")

        titulo("PROXIMAS PRUEBAS DE CONTINUIDAD:")
        
        if pruebas:
            procesar_texto_con_evidencias(
                pruebas,
                txt_pruebas_global
            )
        else:
            documento.add_paragraph("N/A")

        documento.save(
            ruta_entrega_actual
        )

        datos = {
            "turno": turno,
            "incidentes": incidentes,
            "crq": crq,
            "habilitadores": habilitadores,
            "temas": temas,
            "pruebas": pruebas
        }

        with open(
            ruta_json_actual,
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                ensure_ascii=False,
                indent=4
            )

        messagebox.showinfo(
            "Entrega",
            "Cambios guardados correctamente."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )
    
def limpiar_textos():

    txt_incidentes_global.delete("1.0", "end")

    txt_crq.delete("1.0", "end")

    txt_habilitadores_global.delete(
        "1.0",
        "end"
    )

    txt_temas_global.delete(
        "1.0",
        "end"
    )

    txt_pruebas_global.delete(
        "1.0",
        "end"
    )   
    
    
# Esta es la función para las entregas

def ent1():

    # Posición de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()

    nueva_x = x + ancho_principal

    # Si ya está abierta la trae al frente
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "ENTREGA DE TURNO":

            ventana.geometry(f"500x580+{nueva_x}+{y}")
            ventana.lift()
            ventana.focus_force()
            return

    # Crear ventana
    frame_entrega = ctk.CTkToplevel(root)
    frame_entrega.title("ENTREGA DE TURNO")

    ventanas_hijas.append(frame_entrega)

    frame_entrega.transient(root)

    frame_entrega.geometry(f"650x580+{nueva_x}+{y}")

    frame_entrega.resizable(False, False)

    frame_entrega.configure(
        fg_color="#000000"
    )

    # Canvas + Scrollbar

    canvas = tk.Canvas(
        frame_entrega,
        bg="black",
        highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        frame_entrega,
        orient="vertical",
        command=canvas.yview
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    frame_entrega = ctk.CTkFrame(
        canvas,
        fg_color="#000000"
    )

    canvas.create_window(
        (0, 0),
        window=frame_entrega,
        anchor="nw"
    )

    frame_entrega.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )


    def scroll_principal(event):
        try:
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )
        except Exception:
            pass
        
        return "break"
    
    
    widgets_scroll = [
        canvas,
        frame_entrega
    ]
    
    for widget in widgets_scroll:
        widget.bind(
            "<MouseWheel>",
            scroll_principal
        )

    label_titulo = ctk.CTkLabel(
        frame_entrega,
        text="ENTREGA DE TURNO",
        font=("Arial", 14, "bold")
    )
    label_titulo.pack(pady=10)
    
    
    frame_cabecera = ctk.CTkFrame(
        frame_entrega,
        fg_color="transparent"
    )
    
    frame_cabecera.pack(
        fill="x",
        padx=10,
        pady=(5, 20)
    )
    
    frame_izquierda = ctk.CTkFrame(
        frame_cabecera,
        fg_color="transparent"
    )
    
    frame_izquierda.pack(
        side="left",
        anchor="n"
    )
    
    frame_derecha = ctk.CTkFrame(
        frame_cabecera,
        fg_color="transparent"
    )
    
    frame_derecha.pack(
        side="right",
        anchor="n"
    )
    
#    frame_superior = ctk.CTkFrame(
#        frame_entrega,
#        fg_color="transparent"
#    )
#
#    frame_superior.pack(
#        fill="x",
#        padx=10,
#        pady=(5, 15)
#    )
#
#    frame_izquierdo = ctk.CTkFrame(
#        frame_superior,
#        fg_color="transparent"
#    )
#
#    frame_izquierdo.pack(
#        side="left",
#        anchor="n"
#    )
#
#    frame_derecho = ctk.CTkFrame(
#        frame_superior,
#        fg_color="transparent"
#    )
#
#    frame_derecho.pack(
#        side="right",
#        anchor="n",
#        padx=(20, 10)
#    )
    
    global lbl_archivo_actual

    lbl_archivo_actual = ctk.CTkLabel(
        frame_derecha,
        text="ARCHIVO ACTUAL:\n(No hay archivo)",
        text_color="yellow",
        justify="left"
    )

    lbl_archivo_actual.pack(
        pady=(5, 10)
    )

    btn_nueva_entrega = ctk.CTkButton(
        frame_derecha,
        text="NUEVA ENTREGA",
        command=crear_nueva_entrega,
        font=("Arial", 11, "bold")
    )

    btn_nueva_entrega.pack(
        pady=(5, 15)
    )


    btn_guardar = ctk.CTkButton(
        frame_derecha,
        text="GUARDAR CAMBIOS",
        command=guardar_cambios,
        font=("Arial", 11, "bold")
    )

    btn_guardar.pack(
        pady=(0, 15)
    )


    btn_abrir = ctk.CTkButton(
        frame_derecha,
        text="ABRIR ENTREGA",
        command=abrir_entrega,
        font=("Arial", 11, "bold")
    )

    btn_abrir.pack(
        pady=(0,10)
    )


    # =========================
    # FECHA
    # =========================

    from datetime import datetime

    meses = {
        1: "Enero",
        2: "Febrero",
        3: "Marzo",
        4: "Abril",
        5: "Mayo",
        6: "Junio",
        7: "Julio",
        8: "Agosto",
        9: "Septiembre",
        10: "Octubre",
        11: "Noviembre",
        12: "Diciembre"
    }

    fecha_actual = datetime.now()

    fecha_formateada = (
        f"{fecha_actual.day} de "
        f"{meses[fecha_actual.month]} del "
        f"{fecha_actual.year}"
    )

    label_fecha_titulo = ctk.CTkLabel(
        frame_izquierda,
        text="FECHA:",
        font=("Arial", 12, "bold")
    )
    label_fecha_titulo.pack(anchor="w", padx=10, pady=(10,0))

    global label_fecha

    label_fecha = ctk.CTkLabel(
        frame_izquierda,
        text=fecha_formateada
    )

    label_fecha.pack(
        anchor="w",
        padx=20
    )

    # =========================
    # TURNO
    # =========================

    label_turno = ctk.CTkLabel(
        frame_izquierda,
        text="TURNO:",
        font=("Arial", 12, "bold")
    )
    label_turno.pack(anchor="w", padx=10, pady=(15,0))

    global turno_var_global

    turno_var_global = tk.StringVar()

    radio_1 = ctk.CTkRadioButton(
        frame_izquierda,
        text="06:00 am - 02:00 pm",
        variable=turno_var_global,
        value="06:00 am - 02:00 pm"
    )
    radio_1.pack(anchor="w", padx=20)

    radio_2 = ctk.CTkRadioButton(
        frame_izquierda,
        text="02:00 pm - 10:00 pm",
        variable=turno_var_global,
        value="02:00 pm - 10:00 pm"
    )
    radio_2.pack(anchor="w", padx=20)

    radio_3 = ctk.CTkRadioButton(
        frame_izquierda,
        text="10:00 pm - 06:00 am",
        variable=turno_var_global,
        value="10:00 pm - 06:00 am"
    )
    radio_3.pack(anchor="w", padx=20)
    
    
    # =========================
    # INCIDENTES / EVENTOS
    # =========================

    label_incidentes = ctk.CTkLabel(
        frame_entrega,
        text="INCIDENTES // EVENTOS:",
        font=("Arial", 12, "bold"),
        text_color="white"
    )

    label_incidentes.pack(
        anchor="w",
        padx=10,
        pady=(15, 5)
    )

    global txt_incidentes_global
    
    txt_incidentes_global = ctk.CTkTextbox(
        frame_entrega,
        width=585,
        height=200
    )
    
    txt_incidentes_global.pack(
        padx=10,
        pady=(0, 10)
    )
    
    txt_incidentes_global.bind(
        "<FocusIn>",
        lambda e: establecer_widget_activo(
            txt_incidentes_global
        )
    )
    
    # =========================
    # PETICIONES DE CAMBIO
    # =========================

    label_crq = ctk.CTkLabel(
        frame_entrega,
        text="PETICIONES DE CAMBIO PENDIENTES:",
        font=("Arial", 12, "bold"),
        text_color="white"
    )

    label_crq.pack(
        anchor="w",
        padx=10,
        pady=(10, 5)
    )

    btn_cargar_csv = ctk.CTkButton(
        frame_entrega,
        text="CARGAR CSV",
        command=cargar_csv_crq,
        width=150
    )

    btn_cargar_csv.pack(
        pady=(0, 10)
    )
    
    
    

    btn_helix.pack(side=tk.LEFT, padx=5)
    
    btn_evidencia = ctk.CTkButton(
        frame_entrega,
        text="AGREGAR EVIDENCIA",
        command=agregar_evidencia,
        width=150
    )

    btn_evidencia.pack(
        pady=(0, 10)
    )

    global txt_crq

    txt_crq = ctk.CTkTextbox(
        frame_entrega,
        width=585,
        height=300
    )
    
    txt_crq.pack(
        padx=10,
        pady=(0, 10)
    )   
    
    txt_crq.bind(
        "<FocusIn>",
        lambda e: establecer_widget_activo(
            txt_crq
        )
    )

    # =========================
    # HABILITADORES
    # =========================

    label_habilitadores = ctk.CTkLabel(
        frame_entrega,
        text="HABILITADORES:",
        font=("Arial", 12, "bold"),
        text_color="white"
    )

    label_habilitadores.pack(
        anchor="w",
        padx=10,
        pady=(10, 5)
    )

    global txt_habilitadores_global

    txt_habilitadores_global = ctk.CTkTextbox(
        frame_entrega,
        width=585,
        height=200
    )

    txt_habilitadores_global.pack(
        padx=10,
        pady=(0, 10)
    )
    
    txt_habilitadores_global.bind(
        "<FocusIn>",
        lambda e: establecer_widget_activo(
            txt_habilitadores_global
        )
    )

    # =========================
    # TEMAS INFORMATIVOS
    # =========================

    label_temas = ctk.CTkLabel(
        frame_entrega,
        text="TEMAS INFORMATIVOS:",
        font=("Arial", 12, "bold"),
        text_color="white"
    )

    label_temas.pack(
        anchor="w",
        padx=10,
        pady=(10, 5)
    )

    global txt_temas_global

    txt_temas_global = ctk.CTkTextbox(
        frame_entrega,
        width=585,
        height=200
    )

    txt_temas_global.pack(
        padx=10,
        pady=(0, 10)
    )
    
    txt_temas_global.bind(
        "<FocusIn>",
        lambda e: establecer_widget_activo(
            txt_temas_global
        )
    )

    # =========================
    # PROXIMAS PRUEBAS
    # =========================

    label_pruebas = ctk.CTkLabel(
        frame_entrega,
        text="PROXIMAS PRUEBAS DE CONTINUIDAD:",
        font=("Arial", 12, "bold"),
        text_color="white"
    )

    label_pruebas.pack(
        anchor="w",
        padx=10,
        pady=(10, 5)
    )

    global txt_pruebas_global

    txt_pruebas_global = ctk.CTkTextbox(
        frame_entrega,
        width=585,
        height=200
    )

    txt_pruebas_global.pack(
        padx=10,
        pady=(0, 10)
    )

    txt_pruebas_global.bind(
        "<FocusIn>",
        lambda e: establecer_widget_activo(
            txt_pruebas_global
        )
    )
    for widget in [
        txt_incidentes_global,
        txt_crq,
        txt_habilitadores_global,
        txt_temas_global,
        txt_pruebas_global
    ]:
        widget.bind("<MouseWheel>", scroll_principal)
        
        
    for widget in [
        frame_cabecera,
        frame_izquierda,
        frame_derecha,
        label_fecha_titulo,
        label_fecha,
        label_turno,
        radio_1,
        radio_2,
        radio_3,
        lbl_archivo_actual,
        btn_nueva_entrega,
        btn_guardar,
        btn_abrir
    ]:
        widget.bind("<MouseWheel>", scroll_principal)
    
def establecer_widget_activo(widget):

    global widget_activo

    widget_activo = widget

def abrir_entrega():

    global ruta_entrega_actual
    global ruta_json_actual
    global lbl_archivo_actual

    archivo = filedialog.askopenfilename(
        title="Seleccionar entrega",
        filetypes=[("Word", "*.docx")]
    )

    if not archivo:
        return

    try:

        ruta_entrega_actual = archivo

        ruta_json_actual = (
            os.path.splitext(
                ruta_entrega_actual
            )[0]
            + ".json"
        )

        lbl_archivo_actual.configure(
            text=f"ARCHIVO ACTUAL:\n{archivo}"
        )


        if os.path.exists(ruta_json_actual):
        
            with open(
                ruta_json_actual,
                "r",
                encoding="utf-8"
            ) as archivo_json:

                datos = json.load(archivo_json)

            txt_incidentes_global.delete("1.0", "end")
            txt_incidentes_global.insert(
                "1.0",
                datos.get("incidentes", "")
            )

            txt_crq.delete("1.0", "end")
            txt_crq.insert(
                "1.0",
                datos.get("crq", "")
            )

            txt_habilitadores_global.delete("1.0", "end")
            txt_habilitadores_global.insert(
                "1.0",
                datos.get("habilitadores", "")
            )

            txt_temas_global.delete("1.0", "end")
            txt_temas_global.insert(
                "1.0",
                datos.get("temas", "")
            )

            txt_pruebas_global.delete("1.0", "end")
            txt_pruebas_global.insert(
                "1.0",
                datos.get("pruebas", "")
            )

            turno_var_global.set(
                datos.get("turno", "")
            )

        # limpiar_textos()

        messagebox.showinfo(
            "Entrega",
            "Entrega cargada correctamente."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


def formatear_fecha(fecha):

    if not fecha:
        return "Sin datos/Vacío"

    try:

        fecha_obj = datetime.strptime(
            fecha,
            "%Y-%m-%dT%H:%M:%S.000%z"
        )

        return fecha_obj.strftime(
            "%d/%m/%Y, %I:%M:%S %p"
        )

    except:

        return str(fecha)


def consultar_helix():
    

    def formatear_fecha(fecha):

        if not fecha:
            return "Sin datos/Vacío"

        try:


            fecha_obj = datetime.strptime(
                fecha,
                "%Y-%m-%dT%H:%M:%S.000%z"
            )

            from datetime import timezone, timedelta

            fecha_obj = fecha_obj.astimezone(
                timezone(timedelta(hours=-5))
            )

            return fecha_obj.strftime(
                "%d/%m/%Y, %I:%M:%S %p"
            )

        except:

            return str(fecha)
        
        
    def extraer_celular(detalle):

        if not detalle:
            return "Sin datos/Vacío"

        try:

            texto = str(detalle)

            if "Celular Contacto:" not in texto:
                return "Sin datos/Vacío"

            parte = texto.split(
                "Celular Contacto:",
                1
            )[1]

            parte = parte.strip()

            if not parte:
                return "Sin datos/Vacío"

            celular = parte.splitlines()[0].strip()

            return celular if celular else "Sin datos/Vacío"

        except:

            return "Sin datos/Vacío"

    try:

        ventana = ctk.CTkToplevel(root)

        ventana.title("HELIX")
        ventana.geometry("1200x620")

        ventana.transient(root)
        ventana.lift()
        ventana.focus_force()

        # Barra de progreso
        label_progreso = ctk.CTkLabel(
            ventana,
            text="",
            font=("Consolas", 12),
            justify="left",
            anchor="w"
        )

        label_progreso.pack(
            fill="x",
            padx=10,
            pady=(5,0)
        )

        label_progreso.configure(
            text=dedent("""
                ╔══════════════════════════════════════════════╗
                ║      INICIALIZANDO CONSULTA HELIX...         ║
                ╚══════════════════════════════════════════════╝

                📊 CRQs ANALIZADAS: 0/0 Cargando...

                [░░░░░░░░░░░░░░░░░░░░] 0%
            """)
        )

        ventana.update()




        # Textbox
        texto = ctk.CTkTextbox(
            ventana,
            font=("Consolas", 12)
        )

        #usuario = "intcoescrq"
        #password = "P1nk7&c34e6r0"
        
        usuario, password = obtener_credenciales()

        texto.insert("end", "Obteniendo Token...\n")
        ventana.update()

        login_url = "https://bancolombia-restapi.onbmc.com/api/jwt/login"

        response = requests.post(
            login_url,
            headers={
                "Content-Type": "application/x-www-form-urlencoded"
            },
            data={
                "username": usuario,
                "password": password
            },
            verify=False
        )

        token = response.text

        headers = {
            "Authorization": f"AR-JWT {token}"
        }

        texto.insert("end", "Token Obtenido\n")
        ventana.update()

#diassssss




        fecha_inicio = (
            datetime.now() - timedelta(days=30)
        ).strftime("%Y-%m-%dT00:00:00")

        texto.insert(
            "end",
            f"Consultando Desde: {fecha_inicio}\n"
            
        )

        ventana.update()

        url_crq = (
            "https://bancolombia-restapi.onbmc.com"
            "/api/arsys/v1/entry/CHG:Infrastructure%20Change"
            f"?q=(("
            f"'Support Group Name'=\"OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI\" "
            f"OR 'Support Group Name'=\"OC INTEGRADA OPERACION TI 2 CYGNUS\" "
            f"OR 'Support Group Name'=\"INTEGRADA OPERACION TI 2 CYGNUS\""
            f") AND ('Submit Date'>=\"{fecha_inicio}\"))"
            "&fields=values(*)"
        )

        response = requests.get(
            url_crq,
            headers=headers,
            verify=False
        )

        texto.insert(
            "end",
            f"Status CRQ: {response.status_code}\n"
        )

        crq_data = response.json()

        crq_entries = crq_data.get(
            "entries",
            []
        )

        crqs_existentes = {
            crq.get(
                "values",
                {}
            ).get(
                "Infrastructure Change ID",
                ""
            )
            for crq in crq_entries
        }        
        
        

        url_tasks_cygnus = (
            "https://bancolombia-restapi.onbmc.com"
            "/api/arsys/v1/entry/TMS:Task"
            "?q=(("
            "'Assignee Group'=\"OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI\" "
            "OR 'Assignee Group'=\"OC INTEGRADA OPERACION TI 2 CYGNUS\" "
            "OR 'Assignee Group'=\"INTEGRADA OPERACION TI 2 CYGNUS\" "
            "OR 'Support Group Name'=\"OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI\" "
            "OR 'Support Group Name'=\"OC INTEGRADA OPERACION TI 2 CYGNUS\""
            "OR 'Support Group Name'=\"INTEGRADA OPERACION TI 2 CYGNUS\""
            f") AND ('Create Date'>=\"{fecha_inicio}\"))"
            "&fields=values(RootRequestID)"
        )

        r_tasks = requests.get(
            url_tasks_cygnus,
            headers=headers,
            verify=False
        )

        tasks_cygnus = r_tasks.json().get(
            "entries",
            []
        )

        crqs_faltantes = set()

        for task in tasks_cygnus:
        
            root_id = task.get(
                "values",
                {}
            ).get(
                "RootRequestID",
                ""
            )

            if root_id and root_id not in crqs_existentes:
                crqs_faltantes.add(root_id)



        
        for crq_id in crqs_faltantes:
        
            try:
            
                url_crq_individual = (
                    "https://bancolombia-restapi.onbmc.com"
                    "/api/arsys/v1/entry/CHG:Infrastructure%20Change"
                    f"?q=('Infrastructure Change ID'=\"{crq_id}\")"
                    "&fields=values(*)"
                )
        
                r = requests.get(
                    url_crq_individual,
                    headers=headers,
                    verify=False
                )
        
                datos = r.json().get(
                    "entries",
                    []
                )
        
                if datos:
                
                    crq_entries.append(
                        datos[0]
                    )
        
            except Exception:
                pass
        
        
        


        traduccion_crq = {
            "Draft": "Borrador",
            "Request For Authorization": "Petición de autorización",
            "Request For Change": "Petición de cambio",
            "Planning In Progress": "Planificación en curso",
            "Scheduled For Approval": "Programado para aprobación",
            "Scheduled": "Programado",
            "Implementation In Progress": "Implantación en curso",
            "Pending": "Pendiente",
            "Rejected": "Rechazado",
            "Completed": "Terminado",
            "Closed": "Cerrado",
            "Cancelled": "Cancelado"
        }

        traduccion_tarea = {
            "Assigned": "Asignado",
            "Pending": "Pendiente",
            "Staged": "Por fases",
            "Work In Progress": "Trabajo en curso",
            "Completed": "Terminado",
            "Closed": "Cerrado",
            "Cancelled": "Cancelado"
        }

        estados_excluir = {
            "Terminado",
            "Cerrado",
            "Cancelado",
            "Rechazado"
        }

        registros = []
        resumen = []
        crqs_unicas = set()

        total = max(1, len(crq_entries))

        for contador, crq in enumerate(crq_entries, start=1):
        
            porcentaje = int((contador / total) * 100)

            bloques_llenos = max(1, int((contador / total) * 20))

            barra = (
                "█" * bloques_llenos +
                "░" * (20 - bloques_llenos)
            )

            label_progreso.configure(
                text=dedent(f"""
                    ╔══════════════════════════════════════════════╗
                    ║      ANALIZANDO CRQs Y ESTADOS EN HELIX      ║
                    ╚══════════════════════════════════════════════╝
            
                    📊 CRQs ANALIZADAS: {contador}/{total}
            
                    [{barra}] {porcentaje}%
                """)
            )

            ventana.update()

            chg = crq.get(
                "values",
                {}
            )

            crq_id = chg.get(
                "Infrastructure Change ID",
                ""
            )
    
            celular = extraer_celular(
                chg.get(
                    "Detailed Description",
                    ""
                )
            )

            estado_crq = traduccion_crq.get(
                chg.get(
                    "Change Request Status",
                    ""
                ),
                chg.get(
                    "Change Request Status",
                    ""
                )
            )

            if estado_crq in estados_excluir:
                continue
            
            texto.insert(
                "end",
                f"[{contador}/{total}] Consultando tareas de {crq_id}\n"
            )

            texto.see("end")
            ventana.update()


            url_task = (
                "https://bancolombia-restapi.onbmc.com"
                "/api/arsys/v1/entry/TMS:Task"
                f"?q=('RootRequestID'=\"{crq_id}\")"
                "&fields=values(*)"
            )

            try:
            
                r = requests.get(
                    url_task,
                    headers=headers,
                    verify=False,
                    timeout=20
                )

                tareas = r.json().get(
                    "entries",
                    []
                )


            except Exception:
            
                tareas = []

            # SIN TAREAS
            if not tareas:
            
                crqs_unicas.add(crq_id)

                bloque = (
                    f"{crq_id} - "
                    f"{estado_crq} - "
                    f"Sin tarea - "
                    f"Sin estado - "
                    f"{chg.get('Description','')}\n"
                    f"- Promotor: {chg.get('ASCHG','')} - {chg.get('Submitter','')}\n"
                    f"- Celular: {celular}\n"
                    f"{formatear_fecha(chg.get('Scheduled Start Date',''))}\n"
                    f"{formatear_fecha(chg.get('Scheduled End Date',''))}\n"
                    f"{'-'*100}"
                )

                try:
                
                    fecha_orden = datetime.strptime(
                        chg.get(
                            "Scheduled Start Date",
                            ""
                        ),
                        "%Y-%m-%dT%H:%M:%S.000%z"
                    )

                except:
                
                    fecha_orden = datetime.min.replace(
                        tzinfo=datetime.now().astimezone().tzinfo
                    )

                registros.append(
                    (fecha_orden, crq_id, bloque)
                )

                resumen.append(
                    (
                        fecha_orden,
                        crq_id,
                        f"{crq_id} - "
                        f"Sin tarea - "
                        f"{chg.get('Description','')} - "
                        f"{chg.get('ASCHG','')} - "
                        f"{chg.get('Submitter','')}"
                    )
                )

            else:

                tareas_crq = []
                
                tareas_abiertas = []
                
                
                crq_es_cygnus = (
                    chg.get(
                        "Support Group Name",
                        ""
                    ) in {
                        "OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI",
                        "OC INTEGRADA OPERACION TI 2 CYGNUS",
                        "INTEGRADA OPERACION TI 2 CYGNUS"
                    }
                )
                
                for tarea_tmp in tareas:
                
                    estado_tmp = tarea_tmp.get(
                        "values",
                        {}
                    ).get(
                        "Status",
                        ""
                    )
                
                    if estado_tmp in {
                        "Assigned",
                        "Pending",
                        "Staged",
                        "Work In Progress"
                    }:
                        tareas_abiertas.append(tarea_tmp)                
                
                

                for tarea in tareas:
                
                    valores_tarea = tarea.get(
                        "values",
                        {}
                    )
    
    
                    grupo_asignado = (
                        valores_tarea.get(
                            "Assignee Group",
                            ""
                        ) or ""
                    )

                    grupo_soporte = (
                        valores_tarea.get(
                            "Support Group Name",
                            ""
                        ) or ""
                    )

                    es_cygnus = (
                        grupo_asignado in {
                            "OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI",
                            "OC INTEGRADA OPERACION TI 2 CYGNUS",
                            "INTEGRADA OPERACION TI 2 CYGNUS"
                        }
                        or
                        grupo_soporte in {
                            "OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI",
                            "OC INTEGRADA OPERACION TI 2 CYGNUS",
                            "INTEGRADA OPERACION TI 2 CYGNUS"
                        }
                    )

                    if not es_cygnus and not crq_es_cygnus:
                        continue
                    
                    estado_original = valores_tarea.get(
                        "Status",
                        ""
                    )
                                

                    if estado_original not in {
                        "Assigned",
                        "Pending",
                        "Staged",
                        "Work In Progress"
                    }:
                        continue
                    
                    estado_tarea = traduccion_tarea.get(
                        estado_original,
                        estado_original
                    )

                    crqs_unicas.add(crq_id)

                    id_tarea = valores_tarea.get(
                        "Task ID",
                        ""
                    )

                    tareas_crq.append(
                        f"• {id_tarea} - {estado_tarea}"
                    )


                if tareas_crq:

                    tareas_texto = "\n".join(
                        tareas_crq
                    )

                    tareas_resumen = " - ".join(
                        linea.split(" - ")[0].replace("• ", "")
                        for linea in tareas_crq
                    )

                    bloque = (
                        f"{crq_id} - "
                        f"{estado_crq} - "
                        f"{chg.get('Description','')}\n"
                        f"{tareas_texto}\n"
                        f"Promotor: {chg.get('ASCHG','')} - {chg.get('Submitter','')}\n"
                        f"Celular: {celular}\n"
                        f"{formatear_fecha(chg.get('Scheduled Start Date',''))}\n"
                        f"{formatear_fecha(chg.get('Scheduled End Date',''))}\n"
                        f"{'-'*100}"
                    )

                    try:

                        fecha_orden = datetime.strptime(
                            chg.get(
                                "Scheduled Start Date",
                                ""
                            ),
                            "%Y-%m-%dT%H:%M:%S.000%z"
                        )

                    except:

                        fecha_orden = datetime.min.replace(
                            tzinfo=datetime.now().astimezone().tzinfo
                        )

                    registros.append(
                        (fecha_orden, crq_id, bloque)
                    )

                    resumen.append(
                        (
                            fecha_orden,
                            crq_id,
                            f"{crq_id} - "
                            f"{tareas_resumen} - "
                            f"{chg.get('Description','')} - "
                            f"{chg.get('ASCHG','')} - "
                            f"{chg.get('Submitter','')}"
                        )
                    )

        label_progreso.configure(
            text=dedent(f"""
                ╔══════════════════════════════════════════════╗
                ║         ANÁLISIS COMPLETADO  ✅              ║
                ╚══════════════════════════════════════════════╝

                📊 CRQs ANALIZADAS: {total}/{total}

                [████████████████████] 100%
            """)
        )

        ventana.update()

        registros.sort(
            key=lambda x: (
                x[0],
                x[1]
            )
        )
        
        resumen.sort(
            key=lambda x: (
                x[0],
                x[1]
            )
        )

        texto.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )


        texto.delete(
            "1.0",
            "end"
        )

        texto_completo = (
            "=" * 21 +
            f"\nCRQs ENCONTRADAS: {len(crqs_unicas)}\n" +
            f"REGISTROS/TAREAS: {len(registros)}\n" +
            "=" * 21 +
            "\n\n\n" +
            f"{'-'*100}\n" +
            "\n".join(
                bloque for _, _, bloque in registros
            )
        )

        texto_resumen = (
            "\n\n\n\n" +
            "=" * 8 +
            "\nRESUMEN\n" +
            "=" * 8 +
            "\n\n" +
            "\n".join(
                linea for _, _, linea in resumen
            )
        )

        texto.insert(
            "1.0",
            texto_completo + texto_resumen
        )

    except Exception as e:

        if "invalid command name" in str(e):

            messagebox.showinfo(
                "HELIX",
                "Se canceló la operación."
            )

        else:

            messagebox.showerror(
                "HELIX",
                f"Error consultando Helix:\n\n{e}"
            )

def entrega2():

    archivo = filedialog.askopenfilename(
        title="Seleccionar CSV",
        filetypes=[("Archivos CSV", "*.csv")]
    )

    if not archivo:
        return

    try:
        import csv
        from datetime import datetime

        registros = []
        resumen = []

        crqs_unicas = set()

        with open(
            archivo,
            "r",
            encoding="utf-8-sig",
            errors="replace"
        ) as csvfile:

            reader = csv.DictReader(csvfile)
            
            crqs = {}

            for fila in reader:

                def corregir(texto):
                    texto = "" if texto is None else str(texto).strip()
                    return texto if texto else "Sin datos/Vacío"

                id_crq = corregir(fila.get("ID_CRQ"))

                crqs_unicas.add(id_crq)
                estado_crq = corregir(fila.get("Estado_CRQ"))
                
                id_tarea = corregir(fila.get("ID_Tarea"))
                estado_tarea = corregir(fila.get("Estado_Tarea"))
                
                traduccion_crq = {
                    "Draft": "Borrador",
                    "Request For Authorization": "Solicitud de autorización",
                    "Request For Change": "Solicitud de cambio",
                    "Planning In Progress": "Planificación en progreso",
                    "Scheduled For Approval": "Programado para aprobación",
                    "Scheduled": "Programado",
                    "Implementation In Progress": "Implementación en progreso",
                    "Pending": "Pendiente",
                    "Rejected": "Rechazado",
                    "Completed": "Terminado",
                    "Closed": "Cerrado",
                    "Cancelled": "Cancelado"
                }
                
                traduccion_tarea = {
                    "Assigned": "Asignado",
                    "Pending": "Pendiente",
                    "Staged": "Por fases",
                    "Work In Progress": "Trabajo en curso",
                    "Completed": "Terminado",
                    "Closed": "Cerrado",
                    "Cancelled": "Cancelado"
                }
                
                estado_crq = traduccion_crq.get(estado_crq, estado_crq)
                estado_tarea = traduccion_tarea.get(estado_tarea, estado_tarea)

                titulo = corregir(fila.get("Titulo"))
                promotor = corregir(fila.get("Promotor"))
                usuario_red = corregir(fila.get("User_Red"))

                celular = corregir(fila.get("Celular_Contacto"))

                fecha_inicio = corregir(fila.get("Fecha_Inicio"))
                fecha_fin = corregir(fila.get("Fecha_Fin"))


                if id_crq not in crqs:
                
                    try:
                        fecha_orden = datetime.strptime(
                            fecha_inicio.strip(),
                            "%d/%m/%Y, %I:%M:%S %p"
                        )
                    except:
                        fecha_orden = datetime.min

                    crqs[id_crq] = {
                        "estado_crq": estado_crq,
                        "titulo": titulo,
                        "promotor": promotor,
                        "usuario_red": usuario_red,
                        "celular": celular,
                        "fecha_inicio": fecha_inicio,
                        "fecha_fin": fecha_fin,
                        "fecha_orden": fecha_orden,
                        "tareas": []
                    }

                crqs[id_crq]["tareas"].append(
                    f"• {id_tarea} - {estado_tarea}"
                )


        for id_crq, datos in crqs.items():
        
            tareas_texto = "\n".join(
                datos["tareas"]
            )

            bloque = (
                f"{id_crq} - "
                f"{datos['estado_crq']} - "
                f"{datos['titulo']}\n"
                f"{tareas_texto}\n"
                f"Promotor: {datos['promotor']} - {datos['usuario_red']}\n"
                f"Celular: {datos['celular']}\n"
                f"{datos['fecha_inicio']}\n"
                f"{datos['fecha_fin']}\n"
                f"{'-' * 100}"
            )

            registros.append(
                (
                    datos["fecha_orden"],
                    id_crq,
                    bloque
                )
            )

            tareas_resumen = " - ".join(
                tarea.split(" - ")[0].replace("• ", "")
                for tarea in datos["tareas"]
            )

            resumen.append(
                (
                    datos["fecha_orden"],
                    id_crq,
                    f"{id_crq} - "
                    f"{tareas_resumen} - "
                    f"{datos['titulo']} - "
                    f"{datos['promotor']} - "
                    f"{datos['usuario_red']}"
                )
            )




        registros.sort(
            key=lambda x: (
                x[0],
                x[1]
            )
        )

        resumen.sort(
            key=lambda x: (
                x[0],
                x[1]
            )
        )

        texto_completo = (
            "=" * 21 +
            f"\nCRQs ENCONTRADAS: {len(crqs_unicas)}\n" +
            f"REGISTROS/TAREAS: {len(registros)}\n" +
            "=" * 21 +
            "\n\n\n" +
            f"{'-'*100}\n" +
            "\n".join(
                bloque for _, _, bloque in registros
            )
        )

        texto_resumen = (
            "\n\n\n\n" +
            "=" * 8 +
            "\nRESUMEN\n" +
            "=" * 8 +
            "\n\n" +
            "\n".join(
                linea for _, _, linea in resumen
            )
        )

        ventana = ctk.CTkToplevel(root)
        ventana.title("CRQs")
        ventana.geometry("1200x620")
        
        ventana.transient(root)
        ventana.lift()
        ventana.focus_force()

        texto = ctk.CTkTextbox(
            ventana,
            font=("Consolas", 12)
        )
        texto.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        texto.insert(
            "1.0",
            texto_completo + texto_resumen
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"No fue posible procesar el archivo.\n\n{e}"
        )


# Botón MONGO
def mostrar_mongo():
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal

    ventana_cloudshell = ctk.CTkToplevel(root)
    ventana_cloudshell.title("COMANDOS CLI")
    ventana_cloudshell.geometry(f"235x580+{nueva_x}+{y}")
    ventana_cloudshell.configure(fg_color="black")  # ← Aquí se cierra correctamente
    ventanas_hijas.append(ventana_cloudshell)
    ventana_cloudshell.transient(root)

    label_titulo = ctk.CTkLabel(ventana_cloudshell, text="EXTENSIONES MONGO", font=("Arial", 12, "bold"), fg_color="#000000")
    label_titulo.pack(pady=(3, 0))

    comando_validar = """aws cloudformation list-types --visibility PUBLIC --region us-east-1 | jq '.TypeSummaries[] | select(.TypeName == "MongoDB::Atlas::APIKey" or 
  .TypeName == "MongoDB::Atlas::AccessListAPIKey" or 
  .TypeName == "MongoDB::Atlas::AlertConfiguration" or 
  .TypeName == "MongoDB::Atlas::CloudBackUpRestoreJobs" or 
  .TypeName == "MongoDB::Atlas::CloudBackupSchedule" or 
  .TypeName == "MongoDB::Atlas::CloudBackupSnapshot" or 
  .TypeName == "MongoDB::Atlas::Cluster" or 
  .TypeName == "MongoDB::Atlas::CustomDBRole" or 
  .TypeName == "MongoDB::Atlas::DatabaseUser" or 
  .TypeName == "MongoDB::Atlas::EncryptionAtRest" or 
  .TypeName == "MongoDB::Atlas::MaintenanceWindow" or 
  .TypeName == "MongoDB::Atlas::PrivateEndpointAWS" or 
  .TypeName == "MongoDB::Atlas::PrivateEndpointService" or 
  .TypeName == "MongoDB::Atlas::Project" or 
  .TypeName == "MongoDB::Atlas::ProjectIpAccessList" or 
  .TypeName == "MongoDB::Atlas::ServerlessInstance" or 
  .TypeName == "MongoDB::Atlas::ServerlessPrivateEndpoint") | {TypeName, LatestPublicVersion, IsActivated}'"""

    def copiar_comando_mongo(comando):
        ventana_cloudshell.clipboard_clear()
        ventana_cloudshell.clipboard_append(comando)
        ventana_cloudshell.update()
        messagebox.showinfo("Copiado", "Comando copiado al portapapeles, pega el comando en la CLI de AWS para validar las extensiones y su estado")

    def activar_mongo():
        arn_personalizado = simpledialog.askstring("ARN personalizado", "Ingresa el ARN para --execution-role-arn:", parent=root)
        if not arn_personalizado:
            messagebox.showwarning("Advertencia", "No se ingresó ningún ARN.")
            return

        comandos_base = [
            ("MongoDB::Atlas::APIKey", "MongoDB-Atlas-APIKey", 2),
            ("MongoDB::Atlas::AccessListAPIKey", "MongoDB-Atlas-AccessListAPIKey", 2),
            ("MongoDB::Atlas::AlertConfiguration", "MongoDB-Atlas-AlertConfiguration", 2),
            ("MongoDB::Atlas::CloudBackUpRestoreJobs", "MongoDB-Atlas-CloudBackUpRestoreJobs", 2),
            ("MongoDB::Atlas::CloudBackupSchedule", "MongoDB-Atlas-CloudBackupSchedule", 2),
            ("MongoDB::Atlas::CloudBackupSnapshot", "MongoDB-Atlas-CloudBackupSnapshot", 2),
            ("MongoDB::Atlas::Cluster", "MongoDB-Atlas-Cluster", 2),
            ("MongoDB::Atlas::CustomDBRole", "MongoDB-Atlas-CustomDBRole", 2),
            ("MongoDB::Atlas::DatabaseUser", "MongoDB-Atlas-DatabaseUser", 2),
            ("MongoDB::Atlas::EncryptionAtRest", "MongoDB-Atlas-EncryptionAtRest", 2),
            ("MongoDB::Atlas::MaintenanceWindow", "MongoDB-Atlas-MaintenanceWindow", 2),
            ("MongoDB::Atlas::PrivateEndpointAWS", "MongoDB-Atlas-PrivateEndpointAWS", 1),
            ("MongoDB::Atlas::PrivateEndpointService", "MongoDB-Atlas-PrivateEndpointService", 1),
            ("MongoDB::Atlas::Project", "MongoDB-Atlas-Project", 2),
            ("MongoDB::Atlas::ProjectIpAccessList", "MongoDB-Atlas-ProjectIpAccessList", 2),
            ("MongoDB::Atlas::ServerlessInstance", "MongoDB-Atlas-ServerlessInstance", 2),
            ("MongoDB::Atlas::ServerlessPrivateEndpoint", "MongoDB-Atlas-ServerlessPrivateEndpoint", 2)
        ]


        comandos = []

        for alias, public_suffix, version in comandos_base:
            comando = (
        "aws cloudformation activate-type \\\n"
        "  --region us-east-1 \\\n"
        "  --type RESOURCE \\\n"
        f"  --type-name-alias {alias} \\\n"
        "  --public-type-arn arn:aws:cloudformation:us-east-1::type/resource/"
        f"bb989456c78c398a858fef18f2ca1bfc1fbba082/{public_suffix} \\\n"
        f"  --execution-role-arn {arn_personalizado} \\\n"
        f"  --major-version {version}"
    )
            comandos.append(comando)

# ✅ Mostrar una sola vez, con todos los comandos
        mostrar_comando("\n\n".join(comandos), "Activar MONGO")

        
    
    btn_validar_arn = ctk.CTkButton(
        ventana_cloudshell,
        text="VALIDAR ARN DE ROL 'MONGODB'",
        command=lambda: copiar_comando_mongo("aws iam get-role --role-name OPS0001001-mongodb-atlas-extensions-role"),
        font=("Arial", 11, "bold"),
        width=140,  # ancho reducido
        height=20,  # altura más delgada
        corner_radius=10
    )
    btn_validar_arn.pack(pady=5)  # sin fill="x"
    btn_validar_arn.bind("<Enter>", on_enter)
    btn_validar_arn.bind("<Leave>", on_leave)

    btn_validar = ctk.CTkButton(
        ventana_cloudshell,
        text="VALIDAR ESTADO DE EXTENSIONES",
        command=lambda: copiar_comando_mongo(comando_validar),
        font=("Arial", 11, "bold"),
        width=140,
        height=20,
        corner_radius=10
    )
    btn_validar.pack(pady=5)
    btn_validar.bind("<Enter>", on_enter)
    btn_validar.bind("<Leave>", on_leave)

    btn_activar = ctk.CTkButton(
        ventana_cloudshell,
        text="ACTIVAR EXTENSIONES",
        command=activar_mongo,
        font=("Arial", 11, "bold"),
        width=140,
        height=20,
        corner_radius=10
    )
    btn_activar.pack(pady=5)
    btn_activar.bind("<Enter>", on_enter)
    btn_activar.bind("<Leave>", on_leave)
    
    

    frame_rds = ctk.CTkFrame(ventana_cloudshell, fg_color="#000000")
    frame_rds.pack(pady=5)

    label_titulo_rds = ctk.CTkLabel(frame_rds, text="RDS", font=("Arial", 12, "bold"), fg_color="#000000")
    label_titulo_rds.pack(pady=(3, 0))

        # Funciones
    def validar_proteccion_rds():
        nombre = simpledialog.askstring("RDS", "Ingresa el nombre de la instancia RDS:", parent=root)
        if nombre:
            comando = f'aws rds describe-db-instances --db-instance-identifier {nombre} --query "DBInstances[0].DeletionProtection" --output text'
            mostrar_comando(comando, "Validar Protección RDS")
    
    def desactivar_proteccion_rds():
        nombre = simpledialog.askstring("RDS", "Ingresa el nombre de la instancia RDS:", parent=root)
        if nombre:
            comando = f'aws rds modify-db-instance --db-instance-identifier {nombre} --no-deletion-protection'
            mostrar_comando(comando, "Desactivar Protección RDS")
    
    def activar_proteccion_rds():
        nombre = simpledialog.askstring("RDS", "Ingresa el nombre de la instancia RDS:", parent=root)
        if nombre:
            comando = f'aws rds modify-db-instance --db-instance-identifier {nombre} --deletion-protection'
            mostrar_comando(comando, "Activar Protección RDS")
    

    # Botones
    btn_validar = ctk.CTkButton(frame_rds, text="VALIDAR PROTECCIÓN", command=validar_proteccion_rds,
        font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, corner_radius=10)
    btn_validar.pack(pady=2, fill="x")

    btn_desactivar = ctk.CTkButton(frame_rds, text="DESACTIVAR PROTECCIÓN", command=desactivar_proteccion_rds,
        font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, corner_radius=10)
    btn_desactivar.pack(pady=2, fill="x")

    btn_activar = ctk.CTkButton(frame_rds, text="ACTIVAR PROTECCIÓN", command=activar_proteccion_rds,
        font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, corner_radius=10)
    btn_activar.pack(pady=2, fill="x")


    def eliminar_secreto_7dias():
        # Solicita el ARN/ID del secreto
        secret_id = simpledialog.askstring(
            "Secrets Manager",
            "Ingresa el ARN del secreto:",
            parent=root
        )
        if not secret_id:
            return

        # Construye el comando
        comando = f"aws secretsmanager delete-secret --secret-id {secret_id} --recovery-window-in-days 7"

        # Muestra ventana con el comando y copia automático (reutiliza tu helper existente)
        mostrar_comando(comando, "Eliminar secreto (recuperación 7 días)")

    def eliminar_secreto_definitivo():
        # Solicita el ARN/ID del secreto
        secret_id = simpledialog.askstring(
            "Secrets Manager",
            "Ingresa el ARN del secreto:",
            parent=root
        )
        if not secret_id:
            return

        # Construye el comando
        comando = f"aws secretsmanager delete-secret --secret-id {secret_id} --force-delete-without-recovery"

        # Muestra ventana con el comando y copia automático
        mostrar_comando(comando, "Eliminar secreto (definitivo)")

    # ----- SECRETS MANAGER: ELIMINACIÓN -----

    # TÍTULO: Eliminación con recuperación 7 días
    label_titulo_secret_7 = ctk.CTkLabel(
        ventana_cloudshell,
        text="ELIMINACION SECRETO",
        font=("Arial", 12, "bold"),
        fg_color="#000000"
    )
    label_titulo_secret_7.pack(pady=(8, 0))

    # BOTÓN: ELIMINAR 7 DÍAS
    btn_eliminar_7dias = ctk.CTkButton(
        ventana_cloudshell,
        text="ELIMINACIÓN 7 DÍAS",
        command=eliminar_secreto_7dias,
        font=("Arial", 11, "bold"),
        width=160,
        height=20,
        corner_radius=10
    )
    btn_eliminar_7dias.pack(pady=5)
    btn_eliminar_7dias.bind("<Enter>", on_enter)
    btn_eliminar_7dias.bind("<Leave>", on_leave)

    # BOTÓN: ELIMINACIÓN DEFINITIVA
    btn_eliminar_def = ctk.CTkButton(
        ventana_cloudshell,
        text="ELIMINACIÓN DEFINITIVA",
        command=eliminar_secreto_definitivo,
        font=("Arial", 11, "bold"),
        width=160,
        height=20,
        corner_radius=10
    )
    btn_eliminar_def.pack(pady=5)
    btn_eliminar_def.bind("<Enter>", on_enter)
    btn_eliminar_def.bind("<Leave>", on_leave)






    
def generar_ha_info():
    texto = """Cordial saludo. A continuación, se detalla el procedimiento para ambientes productivos:

1. En Helix, crear una Petición de Cambio usando la plantilla:
   Cambio en Producción.Manual.Estandar.Administrativo_Nube AWS - GIOTI.Riesgo = 1

2. Llenar la información obligatoria en el apartado de descripción.

3. Seleccionar los grupos correspondientes:
   - Coordinador de cambios: quien solicita el proceso.
   - Gestores de cambios: OC INTEGRADA OPERACION TI 2 CYGNUS APROBADORES CAMBIOS TI

4. Editar las fechas programadas (no modificar las fechas reales).

5. Guardar la petición y cambiar su estado de 'Borrador' a 'Programado para aprobación'.

Muchas gracias.
"""
    root.clipboard_clear()
    root.clipboard_append(texto)
    root.update()
    messagebox.showinfo("INFO CRQs", "✅ Plantilla para CRQ's copiada al portapapeles.")
    
    

def llenar_plantilla(datos, plantilla_path, salida_path):
    """
    Llena una plantilla de Word con los datos extraídos.
    
    Abre la plantilla de Word, itera a través de sus párrafos y reemplaza
    los marcadores de posición (ej. `{{ID del evento}}`) con los datos
    proporcionados. Luego, guarda y abre el nuevo documento.
    """
    try:
        doc = Document(plantilla_path) # Abre la plantilla de Word.
        for parrafo in doc.paragraphs: # Itera sobre cada párrafo del documento.
            for campo, valor in datos.items(): # Itera sobre cada campo y valor del diccionario de datos.
                marcador = f"{{{{{campo}}}}}" # Crea el marcador de posición a buscar.
                if marcador in parrafo.text: # Verifica si el marcador está en el texto del párrafo.
                    for run in parrafo.runs: # Itera sobre las "runs" (fragmentos de texto) del párrafo.
                        run.text = run.text.replace(marcador, valor) # Reemplaza el marcador con el valor.
        doc.save(salida_path) # Guarda el documento en la ruta de salida.
        os.startfile(salida_path) # Abre el archivo con el programa predeterminado del sistema.
        messagebox.showinfo("Éxito", f"Documento generado correctamente:\n{salida_path}") # Muestra un mensaje de éxito.
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo generar el documento.\nDetalles: {str(e)}") # Maneja y muestra errores si la generación falla.

def iniciar_proceso_crq():
    """Inicia el proceso para la plantilla CRQ."""
    iniciar_proceso()

def iniciar_proceso_task():
    """Inicia el proceso para la plantilla TASK."""
    plantilla_path = obtener_ruta_recurso("Plantilla CYGNUS TAREA CYGNUS.docx") # Obtiene la ruta de la plantilla TASK.
    if not os.path.exists(plantilla_path):
        messagebox.showerror("Error", f"No se encontró la plantilla en {plantilla_path}") # Muestra un error si la plantilla no existe.
        return
    nombre_archivo = f"TASK_{datetime.now().strftime('%d-%m-%Y_%H_%M_%S')}.docx" # Genera el nombre del archivo.
    salida_path = filedialog.asksaveasfilename(
        initialfile=nombre_archivo,
        defaultextension=".docx", # Extensión predeterminada.
        filetypes=[("Archivos Word", "*.docx")],
        title="Guardar documento Word"
    )
    if not salida_path:
        messagebox.showwarning("Aviso", "No se guardó el documento.")
        return
    id_task = os.path.splitext(os.path.basename(salida_path))[0] # Obtiene el ID del archivo.
    datos = {
    "Fecha de Proceso": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    "ID del TASK": id_task
    }
    llenar_plantilla(datos, plantilla_path, salida_path)

def iniciar_proceso_pods():
    """Inicia el proceso para la plantilla PODs."""
    plantilla_path = obtener_ruta_recurso("Plantilla CYGNUS PODs.docx") # Obtiene la ruta de la plantilla PODs.
    if not os.path.exists(plantilla_path):
        messagebox.showerror("Error", f"No se encontró la plantilla en {plantilla_path}")
        return
    nombre_archivo = f"PODs_{datetime.now().strftime('%d-%m-%Y_%H_%M_%S')}.docx" # Genera el nombre del archivo.
    salida_path = filedialog.asksaveasfilename(
        initialfile=nombre_archivo,
        defaultextension=".docx",
        filetypes=[("Archivos Word", "*.docx")],
        title="Guardar documento Word"
    )
    if not salida_path:
        messagebox.showwarning("Aviso", "No se guardó el documento.") # Muestra un aviso si el usuario cancela.
        return
    id_pod = os.path.splitext(os.path.basename(salida_path))[0] # Obtiene el ID del archivo.
    datos = {
        "Fecha de Proceso": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "ID del POD": id_pod,
        "ID del EVENTO/INCIDENTE": id_pod
    }
    llenar_plantilla(datos, plantilla_path, salida_path)

# Funciones de hover
# Función: al pasar el mouse por encima
def on_enter(event):
    widget = event.widget
    # Solo aplicar a widgets de customtkinter
    if isinstance(widget, ctk.CTkButton) or isinstance(widget, ctk.CTkFrame):
        if not hasattr(widget, "original_fg_color"):
            widget.original_fg_color = widget.cget("fg_color")
        widget.configure(fg_color="#9C9C9C")

# Función: al salir el mouse
def on_leave(event):
    widget = event.widget
    if isinstance(widget, ctk.CTkButton) or isinstance(widget, ctk.CTkFrame):
        if hasattr(widget, "original_fg_color"):
            widget.configure(fg_color=widget.original_fg_color)

# Función: hover sobre imagen
def on_enter_image(event):
    widget = event.widget
    if hasattr(widget, "configure") and "border_color" in widget.configure():
        widget.configure(border_color="white", border_width=2)


def on_leave_image(event):
    widget = event.widget
    if hasattr(widget, "configure") and "border_color" in widget.configure():
        widget.configure(border_color="gray", border_width=0)


def mostrar_ventana_certificados():
    ventana_cert = ctk.CTkToplevel(root)
    ventana_cert.title("Certificados")
    ventana_cert.geometry("420x260")
    ventana_cert.resizable(False, False)
    ventana_cert.configure(fg_color="#000000")
    ventana_cert.transient(root)

    # ===== TÍTULO =====
    lbl_titulo = ctk.CTkLabel(
        ventana_cert,
        text="Certificados",
        font=("Arial", 16, "bold"),
        text_color="white"
    )
    lbl_titulo.pack(pady=(20, 25))

    # ===== BOTÓN DESCODIFICAR =====
    btn_descodificar = ctk.CTkButton(
        ventana_cert,
        text="Descodificar",
        height=35,
        width=180,
        corner_radius=10,
        font=("Arial", 13, "bold"),
        command=lambda: messagebox.showinfo(
            "Paso 2",
            "Aquí irá la lógica de decodificación del certificado",
            parent=ventana_cert
        )
    )
    btn_descodificar.pack(pady=10)

    # ===== BOTÓN FINALIZAR =====
    btn_finalizar = ctk.CTkButton(
        ventana_cert,
        text="Finalizar",
        height=32,
        width=140,
        corner_radius=10,
        font=("Arial", 12),
        fg_color="#444444",
        hover_color="#666666",
        command=ventana_cert.destroy
    )
    btn_finalizar.pack(pady=20)


def mostrar_telefonos():
    # Obtener la posición actual de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal

    # Verificar si la ventana ya está abierta
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "Contactos Telefónicos":
            ventana.geometry(f"+{nueva_x}+{y}")
            ventana.lift()
            ventana.focus_force()
            return

    # Crear nueva ventana
    ventana_tel = ctk.CTkToplevel(root)
    ventana_tel.title("Contactos Telefónicos")
    ventanas_hijas.append(ventana_tel)
    ventana_tel.transient(root)
    ventana_tel.geometry(f"530x520+{nueva_x}+{y}")
    ventana_tel.configure(fg_color="black")

    # Crear tabla
    columnas = ("Nombre", "Correo", "Teléfono")
    tabla = ttk.Treeview(ventana_tel, columns=columnas, show="headings")
    tabla.pack(expand=True, fill="both", padx=10, pady=5)
    
    

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="w")


    # Copiar contacto al hacer doble clic
    def copiar_contacto(event):
        item = tabla.selection()
        if item:
            valores = tabla.item(item, "values")
            if "---" in valores[0] or all(v == "" for v in valores):
                return
            texto = f"{valores[0]} ({valores[1]}) - {valores[2]}"
            ventana_tel.clipboard_clear()
            ventana_tel.clipboard_append(texto)
            ventana_tel.update()
            messagebox.showinfo("Copiado", f"Contacto copiado:\n\n{texto}")

    tabla.bind("<Double-1>", copiar_contacto)


    for col in columnas:
        tabla.heading(col, text=col)
        max_width = max(
            [len(str(tabla.set(item, col))) for item in tabla.get_children()] + [len(col)]
        )
        tabla.column(col, anchor="w", width=max_width * 8)  # El ancho se ajustará automáticamente

    # Definir listas de contactos
    contactos_emma = sorted([
        ("Ana Marcela Noreña Ramirez", "amnorena@bancolombia.com.co", "310-468-1239"),
        ("Luis Orlando Monsalve Uribe", "luimonsa@bancolombia.com.co", "300-601-9457"),
        ("Doreliz Coromoto Graffe Toledo", "dgraffe@bancolombia.com.co", "301-362-9499"),
        ("Luis Eduardo Aviles Argel", "laviles@bancolombia.com.co", "312-779-0482"),
        ("Yony Alejandro Castaneda Ramirez", "ycastane@bancolombia.com.co", "301-362-9499"),
        ("Brahyan Francisco Galvan Alvarez", "bgalvan@bancolombia.com.co", "320-568-3984"),
        ("Luiggy Andres Arrieta Moreno", "larrita@bancolombia.com.co", "301-470-2350"),
        ("Juan Diego Gomez Vasquez", "juadigom@bancolombia.com.co", "313-600-9646"),
        ("Albert Moscoso Orrego", "amoscoso@bancolombia.com.co", "321-848-2601"),
    ], key=lambda x: x[0])

    contactos_tam_aws = sorted([
        ("Jose Luis Caro", "crojose@amazon.com", "300-814-6068"),
        ("Fernando Pelaez", "fpelaezt@amazon.com", "300-518-0900"),
    ], key=lambda x: x[0])

    contactos_skillfullers = sorted([
        ("Nilson Jahir Gonzalez Larrota", "nelgonza@bancolombia.com.co", "300-463-6684"),
        ("Yonier Manuel Asprilla Gómez", "yasprill@bancolombia.com.co", "315-484-4692"),
        ("Javier Fernando Camacho Duarte", "jacamach@bancolombia.com.co", "300-489-1128"),
        ("Juan Pablo Reyes Negrette", "jpreyes@bancolombia.com.co", "315-067-5677"),
        ("Ricardo Leon Pelaez Perez", "rpelaez@bancolombia.com.co", "310-279-2585"),
        ("Monica Alexandra Vasquez Ochoa", "moavasqu@bancolombia.com.co", "305-283-6119"),
        ("Mauricio Bohorquez Orozco", "maubohor@bancolombia.com.co", "322-369-3310"),
        ("Wilson Hernán Salazar Herrera", "wsalazar@bancolombia.com.co", "305-305-6917 - 305-895-1001"),
        ("Juan David Valencia Toro", "juvalenc@bancolombia.com.co", "301-797-9089"),
        ("Fernando Ordoñez Bravo", "fordonez@bancolombia.com.co", "315-059-1936"),
    ], key=lambda x: x[0])

    # Insertar contactos por categoría
    def insertar_categoria(nombre_categoria, lista_contactos):
        # Insertar subtítulo con estilo
        tabla.insert("", "end", values=(f"--- {nombre_categoria} ---", "", ""), tags=(nombre_categoria,))

        # Aplicar estilo visual según la categoría
        if nombre_categoria == "EMMA":
            tabla.tag_configure(nombre_categoria, font=("Arial", 13, "bold"), background="#e28080", foreground="#000000")
        elif nombre_categoria == "TAM AWS":
            tabla.tag_configure(nombre_categoria, font=("Arial", 13, "bold"), background="#e6b459", foreground="#000000")
        elif nombre_categoria == "SKILLFULLERS":
            tabla.tag_configure(nombre_categoria, font=("Arial", 13, "bold"), background="#668aec", foreground="#000000")




        # Insertar contactos
        for contacto in lista_contactos:
            tabla.insert("", "end", values=contacto)

        # Separador visual
        tabla.insert("", "end", values=("", "", ""))

    insertar_categoria("EMMA", contactos_emma)
    insertar_categoria("TAM AWS", contactos_tam_aws)
    insertar_categoria("SKILLFULLERS", contactos_skillfullers)

# 
    ajustar_columnas1(tabla)
# tar columnas automáticamente ignorando separadores
def ajustar_columnas1(tabla):
    multiplicadores = {
        "Nombre": 9,
        "Correo": 9,
        "Teléfono": 3
    }
    for col in tabla["columns"]:
        valores_validos = [
            str(tabla.set(item, col))
            for item in tabla.get_children()
            if "---" not in tabla.item(item, "values")[0] and tabla.item(item, "values")[0].strip() != ""
        ]
        max_width = max([len(v) for v in valores_validos] + [len(col)])
        tabla.column(col, width=max_width * multiplicadores.get(col, 7))  # 7 por defecto si no está en el dict

    # Estilo visual con más espacio vertical
    estilo = ttk.Style()
    estilo.theme_use("default")
    estilo.configure("Treeview", background="white", foreground="black", rowheight=28, fieldbackground="white")
    estilo.map("Treeview", background=[("selected", "gray")])



    # Ordena alfabéticamente las listas de contactos antes de insertarlas.
    contactos_emma = sorted([
        ("Ana Marcela Noreña Ramirez", "amnorena@bancolombia.com.co", "310-468-1239"),
        ("Luis Orlando Monsalve Uribe", "luimonsa@bancolombia.com.co", "300-601-9457"),
        ("Doreliz Coromoto Graffe Toledo", "dgraffe@bancolombia.com.co", "301-362-9499"),
        ("Luis Eduardo Aviles Argel", "laviles@bancolombia.com.co", "312-779-0482"),
        ("Yony Alejandro Castaneda Ramirez", "ycastane@bancolombia.com.co", "301-362-9499"), #
        ("Brahyan Francisco Galvan Alvarez", "bgalvan@bancolombia.com.co", "320-568-3984"),
        ("Luiggy Andres Arrieta Moreno", "larrita@bancolombia.com.co", "301-470-2350"),
        ("Juan Diego Gomez Vasquez", "juadigom@bancolombia.com.co", "313-600-9646"),
        ("Albert Moscoso Orrego", "amoscoso@bancolombia.com.co", "321-848-2601"),
    ], key=lambda x: x[0])
    
    contactos_tam_aws = sorted([
        ("Jose Luis Caro", "crojose@amazon.com", "300-814-6068"),
        ("Fernando Pelaez", "fpelaezt@amazon.com", "300-518-0900"),
    ], key=lambda x: x[0])
    
    contactos_skillfullers = sorted([
        ("Nilson Jahir Gonzalez Larrota", "nelgonza@bancolombia.com.co", "300-463-6684"), #
        ("Yonier Manuel Asprilla Gómez", "yasprill@bancolombia.com.co", "315-484-4692"),
        ("Javier Fernando Camacho Duarte", "jacamach@bancolombia.com.co", "300-489-1128"),
        ("Juan Pablo Reyes Negrette", "jpreyes@bancolombia.com.co", "315-067-5677"),
        ("Ricardo Leon Pelaez Perez", "rpelaez@bancolombia.com.co", "310-279-2585"),
        ("Monica Alexandra Vasquez Ochoa", "moavasqu@bancolombia.com.co", "305-283-6119"),
        ("Mauricio Bohorquez Orozco", "maubohor@bancolombia.com.co", "322-369-3310"),
        ("Wilson Hernán Salazar Herrera", "wsalazar@@bancolombia.com.co", "305-305-6917 - 305-895-1001"), #
        ("Juan David Valencia Toro", "juvalenc@bancolombia.com.co", "301-797-9089"),
        ("Fernando Ordoñez Bravo", "fordonez@bancolombia.com.co", "315-059-1936"),
    ], key=lambda x: x[0])

    tabla.insert("", "end", values=(f"--- {nombre_categoria} ---", "", ""))
    for contacto in lista_contactos:
        tabla.insert("", "end", values=contacto)
    # Separador visual más limpio
    tabla.insert("", "end", values=(" ", " ", " "))
        

    insertar_categoria("EMMA", contactos_emma)
    insertar_categoria("TAM AWS", contactos_tam_aws)
    insertar_categoria("SKILLFULLERS", contactos_skillfullers)

    # Estilo visual
    estilo = ttk.Style()
    estilo.theme_use("default")
    estilo.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white")
    estilo.map("Treeview", background=[("selected", "gray")])




def ingreso_directo_cluster():
    """
    Copia el comando para ingresar directamente al PRIMER cluster listado en us-east-1.
    Compatible con Git Bash / WSL (usa $(...) para sustitución de comandos).
    """
    comando = 'aws eks update-kubeconfig --name $(aws eks list-clusters --region us-east-1 --query "clusters[0]" --output text) --region us-east-1'
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update_idletasks()
    messagebox.showinfo("INGRESO ∞", "Comando copiado al portapapeles.", parent=root)


def ingresar_a_cluster():
    """
    Pide el nombre del cluster y copia 'aws eks update-kubeconfig --name <cluster>' (Git Bash/WSL).
    """
    nombre_cluster = simpledialog.askstring("Nombre del Cluster", "Ingresa el nombre del Cluster:", parent=root)
    if not nombre_cluster:
        return
    copiar_ingresar_cluster(nombre_cluster)


def copiar_ingreso_directo(parent=None):
    """
    Copia al portapapeles el comando para ingresar al PRIMER cluster listado en us-east-1.
    Usa sintaxis $(...) compatible con Git Bash / WSL.
    """
    comando = 'aws eks update-kubeconfig --name $(aws eks list-clusters --region us-east-1 --query "clusters[0]" --output text) --region us-east-1'
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update_idletasks()
    messagebox.showinfo("INGRESO ∞", "Comando copiado al portapapeles.", parent=parent or root)




def listar_cluster():
    """Genera y copia el comando para listar clusters."""
    comando = "aws eks list-clusters --region us-east-1"
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update()
    messagebox.showinfo("Copiado", "El comando ha sido copiado al portapapeles.")




def mostrar_comando(comando, titulo):
    """Muestra un cuadro de texto con un comando y permite copiarlo."""
    ventana_comando = ctk.CTkToplevel(root)
    ventana_comando.title(f"Comando {titulo}")
    ventana_comando.geometry("800x400")
    ventana_comando.configure(fg_color="black")
    ventana_comando.transient(root)

    # Cuadro de texto
    cuadro_texto = CTkTextbox(
        ventana_comando,
        wrap="word",
        font=("Consolas", 10)
    )
    cuadro_texto.pack(expand=True, fill="both", padx=10, pady=5)
    cuadro_texto.insert("1.0", comando)
    cuadro_texto.configure(state="normal")

    # Botón copiar (manual)
    boton_copiar = ctk.CTkButton(
        ventana_comando,
        text="Copiar al portapapeles",
        command=lambda: copiar_comando(comando, parent=ventana_comando),
        font=("Arial", 11, "bold"),
        height=BUTTON_HEIGHT,
        corner_radius=10
    )
    boton_copiar.pack(pady=5)
    boton_copiar.bind("<Enter>", on_enter)
    boton_copiar.bind("<Leave>", on_leave)

    # ✅ Copiado automático SILENCIOSO
    try:
        root.clipboard_clear()
        root.clipboard_append(comando)
        root.update_idletasks()
    except Exception:
        pass



def extraer_nombres_pods(raw_text):
    """
    Acepta:
      - Salida pegada de `kubectl get pods` (varias líneas).
      - Una sola línea con nombres separados por espacios.
    Devuelve:
      - Lista de nombres de pods (sin vacíos y sin duplicados), en orden de aparición.
    """
    if not raw_text:
        return []

    raw_text = raw_text.strip()

    nombres = []
    if "\n" in raw_text:
        # Caso: salida de `kubectl get pods` (varias líneas)
        for line in raw_text.splitlines():
            parts = line.strip().split()
            if parts:
                # El primer token de la línea es el nombre del pod
                nombres.append(parts[0])
    else:
        # Caso: nombres separados por espacios en una sola línea
        nombres = [t for t in raw_text.split(" ") if t.strip()]

    # Quitar duplicados preservando el orden
    vistos = set()
    únicos = []
    for n in nombres:
        if n not in vistos:
            únicos.append(n)
            vistos.add(n)

    return únicos


# === COPIADOS INDIVIDUALES PARA CADA BOTÓN ===


def copiar_top(namespace, parent=None):
    """Copia el comando TOP para el namespace dado."""
    comando = f"kubectl.exe top pod -n {namespace} --use-protocol-buffers"
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update_idletasks()
    messagebox.showinfo("TOP", "Comando TOP copiado al portapapeles.", parent=parent or root)




def copiar_no_running(parent=None):
    """
    Copia al portapapeles el comando para listar pods que NO están en estado 'Running'
    usando Git Bash / WSL (grep).
    """
    comando = "kubectl get pods -A -owide |grep -v Running"
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update_idletasks()
    messagebox.showinfo("NO RUNNING", "Comando copiado al portapapeles.", parent=parent or root)



def copiar_ingresar_cluster(cluster_name, parent=None):
    """Copia el comando para ingresar al cluster específico (bash/WSL)."""
    comando = f"aws eks update-kubeconfig --name {cluster_name} --region us-east-1"
    root.clipboard_clear()
    root.clipboard_append(comando)
    root.update_idletasks()
    messagebox.showinfo("INGRESO CLUSTER", "Comando copiado al portapapeles.", parent=parent or root)



def abrir_info_certificado():
    ventana = ctk.CTkToplevel(root)
    ventana.title("Información del Certificado")
    ventana.geometry("900x600")
    ventana.configure(fg_color="#000000")
    ventana.transient(root)



    # --- Entrada de certificado ---
    label_in = ctk.CTkLabel(ventana, text="PEGA EL CERTIRFICADO:", font=("Consolas", 11, "bold"))
    label_in.pack(anchor="w", padx=10, pady=(10, 2))

    entrada = CTkTextbox(
        ventana,
        height=180,
        wrap="word",
        font=("Consolas", 11)   # ⬅️ AQUÍ se controla el tamaño
    )
    entrada.pack(fill="x", padx=10)

    # --- Salida de información ---
    label_out = ctk.CTkLabel(ventana, text="INFORMACIÓN DEL CERTIFICADO:", font=("Consolas", 11, "bold"))
    label_out.pack(anchor="w", padx=10, pady=(10, 2))

    salida = CTkTextbox(
        ventana,
        height=260,
        wrap="word",
        font=("Consolas", 11)   # ⬅️ MISMO tamaño que el decoder
    )
    salida.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    # --- Botón procesar ---
    def mostrar_info():
        salida.delete("1.0", "end")
        pem_text = entrada.get("1.0", "end").strip()

        if "BEGIN CERTIFICATE" not in pem_text:
            salida.insert("end", "❌ Certificado PEM inválido.\n")
            return

        try:
            cert = x509.load_pem_x509_certificate(
                pem_text.encode(),
                default_backend()
            )

            # ---------- INFORMACIÓN ----------
            info = []
            info.append("===== DATOS DEL CERTIFICADO =====\n\n")
            info.append(f"Subject:\n{cert.subject.rfc4514_string()}\n\n")
            info.append(f"Issuer/Emisor:\n{cert.issuer.rfc4514_string()}\n\n")
            info.append(f"⏳ Válido desde:\n{cert.not_valid_before}\n\n")
            info.append(f"⌛ Válido hasta:\n{cert.not_valid_after}\n\n")
            info.append(f"Algoritmo de firma:\n{cert.signature_hash_algorithm.name}\n\n")
            info.append(f"Clave pública:\n{cert.public_key().__class__.__name__}\n\n")

            try:
                san = cert.extensions.get_extension_for_class(
                    x509.SubjectAlternativeName
                ).value
                dns = san.get_values_for_type(x509.DNSName)
                ips = san.get_values_for_type(x509.IPAddress)

                if dns:
                    info.append("🌐 DNS:\n" + "\n".join(dns) + "\n")
                if ips:
                    info.append("📡 IPs:\n" + "\n".join(map(str, ips)) + "\n")
            except Exception:
                info.append("🌐 SAN: No presente\n")

            salida.insert("end", "\n".join(info))

        except Exception as e:
            salida.insert("end", f"❌ Error procesando certifica﻿do:\n{e}")

    btn = ctk.CTkButton(
        ventana,
        text="MOSTRAR INFO",
        command=mostrar_info,
        height=30,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn.pack(pady=5)


def normalizar_pem(pem_raw: str) -> str:
    # Extraer TODOS los bloques CERTIFICATE
    certs = re.findall(
        r"-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----",
        pem_raw,
        re.DOTALL
    )

    if not certs:
        raise ValueError("No se encontró ningún certificado PEM válido")

    # Tomamos el PRIMER certificado (comportamiento CertLogik)
    body = certs[0]
    body = re.sub(r"\s+", "", body)

    wrapped = "\n".join(textwrap.wrap(body, 64))

    return (
        "-----BEGIN CERTIFICATE-----\n"
        + wrapped +
        "\n-----END CERTIFICATE-----"
    )



def procesar_certificado(entrada, salida_cert, salida_info):
    salida_cert.delete("1.0", "end")
    salida_info.delete("1.0", "end")

    pem_raw = entrada.get("1.0", "end").strip()
    if not pem_raw:
        salida_info.insert("end", "❌ No se ingresó ningún certificado")
        return

    try:
        pem_formateado = normalizar_pem(pem_raw)

        cert = x509.load_pem_x509_certificate(
            pem_formateado.encode()
        )

        # ---------- CERTIFICADO ----------
        salida_cert.insert("end", pem_formateado)

        # ---------- INFORMACIÓN ----------
        info = []
        info.append("===== DATOS DEL CERTIFICADO =====\n\n")
        info.append(f"Subject:\n{cert.subject.rfc4514_string()}\n\n")
        info.append(f"Issuer/Emisor:\n{cert.issuer.rfc4514_string()}\n\n")
        info.append(f"⏳ Válido desde:\n{cert.not_valid_before}\n\n")
        info.append(f"⌛ Válido hasta:\n{cert.not_valid_after}\n\n")
        info.append(f"Algoritmo de firma:\n{cert.signature_hash_algorithm.name}\n\n")
    
        info.append(f"Clave pública:\n{cert.public_key().__class__.__name__}\n\n")

        try:
            san = cert.extensions.get_extension_for_class(
                x509.SubjectAlternativeName
            ).value
            info.append("\nSANs:\n")
            for name in san:
                info.append(f" - {name.value}\n")
        except Exception:
            info.append("\nSANs: No definidos\n")

        salida_info.insert("end", "".join(info))

    except Exception as e:
        salida_info.insert(
            "end",
            "❌ No se pudo decodificar el certificado.\n\n"
            "Verifique que sea un certificado X.509 válido.\n\n"
            f"Detalle técnico:\n{e}"
        )

def abrir_encoder_certificado():
    ventana = ctk.CTkToplevel(root)
    ventana.title("Codificar Certificado Secret Manager")
    ventana.geometry("900x600")
    ventana.configure(fg_color="#000000")
    ventana.transient(root)

    # Título
    ctk.CTkLabel(
        ventana,
        text="PEGAR CERTIFICADO:",
        font=("Consolas", 11, "bold"),
        text_color="white"
    ).pack(pady=(10, 5))

    # Entrada
    entrada = ctk.CTkTextbox(
        ventana,
        height=220,
        font=("Consolas", 11)
    )
    entrada.pack(fill="x", padx=15, pady=5)

    # Salida
    ctk.CTkLabel(
        ventana,
        text="CERTIFICADO FORMATEADO (64 caracteres por línea - Listo para Secret Manager ):",
        font=("Consolas", 11, "bold"),
        text_color="white"
    ).pack(pady=(10, 5))

    salida = ctk.CTkTextbox(
        ventana,
        font=("Consolas", 11)
    )
    salida.pack(expand=True, fill="both", padx=15, pady=5)

    # Botón procesar
    ctk.CTkButton(
        ventana,
        text="PROCESAR",
        font=("Arial", 13, "bold"),
        height=36,
        command=lambda: procesar_encoder(entrada, salida)
    ).pack(pady=(5, 15))

def procesar_encoder(entrada, salida):
    salida.delete("1.0", "end")

    texto = entrada.get("1.0", "end").strip()
    if not texto:
        salida.insert("end", "❌ No se ingresó ningún certificado")
        return

    try:
        # 1️⃣ Normaliza el certificado (saltos reales cada 64 chars)
        pem_normal = normalizar_pem(texto)

        # 2️⃣ Convierte saltos reales en \n literales
        pem_escapado = pem_normal.replace("\n", "\\n")

        # 3️⃣ Muestra el resultado listo para Secret Manager
        salida.insert("end", pem_escapado)

    except Exception as e:
        salida.insert(
            "end",
            "❌ No se pudo codificar el certificado.\n\n"
            "Verifique que el texto contenga un CERTIFICATE válido.\n\n"
            f"Detalle técnico:\n{e}"
        )

def abrir_decoder_certificado():
    ventana = ctk.CTkToplevel(root)
    ventana.title("Descodificar Certificado")
    ventana.geometry("900x600")
    ventana.configure(fg_color="#000000")
    ventana.transient(root)

    # ===== TÍTULO ENTRADA =====
    ctk.CTkLabel(
        ventana,
        text="PEGAR CERTIFICADO:",
        font=("Consolas", 11, "bold"),
        text_color="white"
    ).pack(pady=(10, 5))

    # ===== TEXTO DE ENTRADA =====
    entrada = ctk.CTkTextbox(
        ventana,
        height=180,
        font=("Consolas", 11)
    )
    entrada.pack(fill="x", padx=15, pady=5)

    # ===== FRAME INFERIOR (2 COLUMNAS) =====
    frame_resultados = ctk.CTkFrame(ventana, fg_color="#000000")
    frame_resultados.pack(expand=True, fill="both", padx=15, pady=10)

    frame_resultados.columnconfigure(0, weight=1)
    frame_resultados.columnconfigure(1, weight=1)

    # ===== COLUMNA IZQUIERDA – CERTIFICADO =====
    frame_cert = ctk.CTkFrame(frame_resultados, fg_color="#1E1E1E")
    frame_cert.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

    ctk.CTkLabel(
        frame_cert,
        text="CERTIFICADO:",
        font=("Consolas", 11, "bold"),
        text_color="white"
    ).pack(pady=5)

    salida_cert = ctk.CTkTextbox(
        frame_cert,
        font=("Consolas", 11)
    )
    salida_cert.pack(expand=True, fill="both", padx=5, pady=5)

    # ===== COLUMNA DERECHA – INFO =====
    frame_info = ctk.CTkFrame(frame_resultados, fg_color="#1E1E1E")
    frame_info.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

    ctk.CTkLabel(
        frame_info,
        text="INFORMACIÓN DEL CERTIFICADO:",
        font=("Consolas", 11, "bold"),
        text_color="white"
    ).pack(pady=5)

    salida_info = ctk.CTkTextbox(
        frame_info,
        font=("Consolas", 11)
    )
    salida_info.pack(expand=True, fill="both", padx=5, pady=5)

    # ===== BOTÓN PROCESAR =====
    ctk.CTkButton(
        ventana,
        text="PROCESAR",
        font=("Arial", 13, "bold"),
        height=36,
        command=lambda: procesar_certificado(entrada, salida_cert, salida_info)
    ).pack(pady=(5, 15))

def generar_comando_kubectl():
    """
    Muestra la ventana del generador de comandos de kubectl.
    """
    # Obtener la posición actual de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    
    # Calcular la nueva posición de la ventana hija
    nueva_x = x + ancho_principal
    
    # Verificar si la ventana ya está abierta
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "GENERADOR DE COMANDOS":
            # Reposicionar la ventana
            ventana.geometry(f"+{nueva_x}+{y}") #
            # Enfocarla
            ventana.lift()
            ventana.focus_force()
            return
            
    # Si no existe, crear una nueva ventana
    # Crear la ventana


    # Ventana hija (como ya la tienes)
    ventana_opciones = ctk.CTkToplevel(root)
    ventana_opciones.title("GENERADOR DE COMANDOS")
    ventanas_hijas.append(ventana_opciones)
    ventana_opciones.transient(root)
    ventana_opciones.geometry(f"235x580+{nueva_x}+{y}")
    ventana_opciones.configure(fg_color="#000000")

    # (Opcional) Permitir redimensionar un poco la ventana
    ventana_opciones.resizable(True, True)
    ventana_opciones.minsize(235, 300)

    # === Canvas + Scrollbar (igual que tu ventana de Enlaces) ===
    canvas = tk.Canvas(ventana_opciones, bg="black", highlightthickness=0)
    scrollbar = ttk.Scrollbar(ventana_opciones, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    # Ubicación: barra a la derecha, canvas llena resto
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # Frame interno dentro del canvas: aquí va TODO tu contenido del generador
    frame_kubectl = ctk.CTkFrame(canvas, fg_color="#000000")
    canvas_window = canvas.create_window((0, 0), window=frame_kubectl, anchor="nw")

    # Ajustar el scroll y el ancho dinámico al cambiar tamaño de contenidos/ventana
    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig(canvas_window, width=canvas.winfo_width())

    frame_kubectl.bind("<Configure>", on_frame_configure)

    # Habilitar desplazamiento con la rueda del mouse (Windows)
    def on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", on_mousewheel)

    # (Opcional para macOS/Linux con trackpad)
    def on_linux_scroll(event):
        canvas.yview_scroll(1 if event.num == 5 else -1, "units")

    canvas.bind_all("<Button-4>", on_linux_scroll)  # scroll up
    canvas.bind_all("<Button-5>", on_linux_scroll)  # scroll down

    # Configuración de columnas del frame interno (solo ancho; evita altura exagerada)
    frame_kubectl.columnconfigure(0, weight=1)
    frame_kubectl.columnconfigure(1, weight=1)




    def generar_comando_ns():
        namespace = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if namespace:
            comando = f"kubectl get events --sort-by=.metadata.creationTimestamp -n {namespace} | grep -e Warning"
            root.clipboard_clear()
            root.clipboard_append(comando)
            root.update()
            messagebox.showinfo("Copiado", "El comando ha sido copiado al portapapeles.")
        






        


    def eliminar_pods():
        pods_input = simpledialog.askstring(
            "Pods",
            "Ingresa los nombres de los pods:\n\n"
            "• Puedes pegar la salida de 'kubectl get pods'\n"
            "• O escribirlos separados por espacios (ej: pod-a pod-b pod-c)",
            parent=root
        )
        if not pods_input:
            return
    
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return
    
        namespace = namespace_input.strip()
    
        # ✅ Nuevo: aceptar ambos formatos (lista con saltos de línea o una sola línea con espacios)
        pods = extraer_nombres_pods(pods_input)
        if not pods:
            messagebox.showwarning("DELETE", "No se detectaron nombres de pods válidos.")
            return
    
        # 1) Comandos individuales
        comandos_individuales = "\n".join([f"kubectl delete pod -n {namespace} {pod}" for pod in pods])
    
        # 2) Comando único con todos los pods
        comando_unico = f"kubectl.exe delete pod -n {namespace} " + " ".join(pods)
    
        # Mostrar ambos (sin copiar automáticamente)

        comandos_final = (
            "### Comandos individuales\n" +
            "---------------------------------\n" +
            comandos_individuales +
            "\n\n### Comando único\n" +
            "---------------------------------\n" +
            comando_unico + "\n"
        )

    
        mostrar_comando(comandos_final, "Eliminar PODs")
    
    

    def generar_logs():
        pods_input = simpledialog.askstring("Pods", "Ingresa los nombres de los pods (puedes pegar la salida de 'kubectl get pods'):", parent=root)
        if not pods_input:
            return
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root) # Pide el namespace.
        if not namespace_input:
            return
        pod_lines = pods_input.strip().splitlines()
        pods = [line.split()[0] for line in pod_lines if line.strip()]
        namespace = namespace_input.strip()
        comando = "for pod in \\\n" # Construye el comando de logs.
        for pod in pods:
            comando += f"     {pod} \\\n" #
        comando += f";\ndo\n"
        comando += f'    echo "Logs for pod: $pod"\n'
        comando += f"    kubectl logs -n {namespace} $pod |\n"
        comando += f"    grep -i -E 'error|failed|Failed|TIMEOUT|insufficient|unsupported|Exception|stopped|exception|statuscode|ready|fatal|peering|failing|undefined|url|messageid|database|ssl|detected|unable|Unable|authorized|certificate|certificado|certificates|unknown|status|504|500|GATEWAY_TIMEOUT|rejected|fatal|GATEWAY|TIMEOUT|KEYSTORE|null|RBAC|denied|SSL|ssl|INVALIDA|invalida|secret|Error|error|ERROR|conficts|refused|REFUSED|jwk|JWK|jwt|JWT|Server Error|not found|invalid|ready'\n"
        comando += "done"
        mostrar_comando(comando, "Logs")



    def generar_logs_sss():
        # Pide los pods (puedes pegar 'kubectl get pods')
        pods_input = simpledialog.askstring("Pods", "Ingresa los nombres de los pods (puedes pegar la salida de 'kubectl get pods'):", parent=root)
        if not pods_input:
            return

        # Pide el namespace
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        # Procesa la lista de pods
        pod_lines = pods_input.strip().splitlines()
        pods = [line.split()[0] for line in pod_lines if line.strip()]
        namespace = namespace_input.strip()

        # Construye el script SIN grep
        comando = "for pod in \\\n"
        for pod in pods:
            comando += f" {pod} \\\n"
        comando += f";\ndo\n"
        comando += ' echo "Logs for pod: $pod"\n'
        comando += f" kubectl logs -n {namespace} $pod\n"
        comando += "done"

        # Muestra y copia
        mostrar_comando(comando, "Logs (SIN GREP)")


            




    def pods_no_running():
        """
        Copia el comando NO RUNNING (Git Bash/WSL) al portapapeles.
        """
        copiar_no_running()




    def pods_live_monitor():
        pods_input = simpledialog.askstring("Pods", "Ingresa los nombres de los pods (puedes pegar la salida de 'kubectl get pods'):", parent=root)
        if not pods_input:
            return
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        pod_lines = pods_input.strip().splitlines()
        pods = [line.split()[0] for line in pod_lines if line.strip()]
        namespace = namespace_input.strip()

        # Construye el filtro de pods para grep
        grep_pods = " |grep " + " ".join([f"-e {pod}" for pod in pods])

        # Usa comillas simples para el f-string y deja las dobles dentro sin escapar
        comando = (
            f'while true; do kubectl get po -n {namespace}{grep_pods}; '
            'echo ""; echo; echo; echo; echo "Actualizando..."; '
            'date +"%Y-%m-%d %H:%M:%S"; echo ""; sleep 5; done'
        )
        mostrar_comando(comando, "LIVE")



    
    label_eks = ctk.CTkLabel(frame_kubectl, text="EKS", font=("Arial", 12, "bold"), fg_color="#000000")
    label_eks.grid(row=0, column=0, columnspan=2,   pady=(3, 0), sticky="ew")

    # 🔹 PODs LIVE y TOP POD    
    frame_pods = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_pods.grid(row=1, column=0, columnspan=2, pady=1, sticky="ew")


    # Configurar 3 columnas
    frame_pods.columnconfigure(0, weight=1)
    frame_pods.columnconfigure(1, weight=1)
    frame_pods.columnconfigure(2, weight=1)



    # Botón LIVE
    btn_pods_live = ctk.CTkButton(
        frame_pods,
        text="LIVE",
        command=pods_live_monitor,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=10
    )
    btn_pods_live.grid(row=0, column=0, padx=5, pady=5, sticky="ew")



    # Botón TOP




    def generar_comando_top():
        """
        Pide namespace y copia el comando 'kubectl top pod' (Git Bash/WSL).
        """
        namespace = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace:
            return
        copiar_top(namespace)

    
    

    btn_top_pod = ctk.CTkButton(
        frame_pods,
        text="TOP",
        command=generar_comando_top,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=20
    )
    btn_top_pod.grid(row=0, column=1, padx=5, pady=5, sticky="ew")



    def generar_rollout():
        namespace = simpledialog.askstring(
            "Namespace",
            "Ingresa el Namespace:",
            parent=root
        )

        if not namespace:
            return

        deployments_texto = simpledialog.askstring(
            "Deployments",
            "Pega la salida de kubectl get deployment -n " + namespace,
            parent=root
        )

        if not deployments_texto:
            return

        deployments = []

        for linea in deployments_texto.splitlines():
            linea = linea.strip()

            if not linea or linea.startswith("NAME"):
                continue

            deployments.append(linea.split()[0])

        comandos = "\n".join(
            f"kubectl rollout restart deployment/{dep} -n {namespace}"
            for dep in deployments
        )

        mostrar_comando(comandos, "Rollout Restart")
    

    def generar_hpa():
        # Pide el namespace
        namespace = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace:
            return

        # Construye el comando
        comando = f"kubectl.exe get hpa -n {namespace}"

        # Muestra y copia usando tu helper
        mostrar_comando(comando, "Listar HPA")


    def exportar_backups_kubectl():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        ns = ns.strip()

        deps_input = simpledialog.askstring(
            "Deployments",
            "Pega la salida de 'kubectl get deployment -n <ns>'\n"
            "o escribe nombres separados por espacios/lineas.\n"
            "Deja en blanco para omitir.",
            parent=root
        )
        cms_input = simpledialog.askstring(
            "ConfigMaps",
            "Pega la salida de 'kubectl get configmap -n <ns>'\n"
            "o escribe nombres separados por espacios/lineas.\n"
            "Deja en blanco para omitir.",
            parent=root
        )
        hpas_input = simpledialog.askstring(
            "HPAs",
            "Pega la salida de 'kubectl get hpa -n <ns>'\n"
            "o escribe nombres separados por espacios/lineas.\n"
            "Deja en blanco para omitir.",
            parent=root
        )

        def extraer_nombres(raw_text):
            if not raw_text:
                return []
            raw_text = raw_text.strip()
            if "\n" not in raw_text and " " in raw_text:
                nombres = [t for t in raw_text.split(" ") if t.strip()]
            else:
                nombres = []
                for line in raw_text.splitlines():
                    parts = line.strip().split()
                    if parts:
                        nombres.append(parts[0])
            vistos = set()
            resultado = []
            for n in nombres:
                if n not in vistos:
                    resultado.append(n)
                    vistos.add(n)
            return resultado

        deployments = extraer_nombres(deps_input)
        configmaps = extraer_nombres(cms_input)
        hpas = extraer_nombres(hpas_input)

        comandos = []
        for name in deployments:
            comandos.append(f"kubectl.exe get deployment {name} -n {ns} -o yaml > {name}_deployment.txt")
        for name in configmaps:
            comandos.append(f"kubectl.exe get configmap {name} -n {ns} -o yaml > {name}_configmap.txt")
        for name in hpas:
            comandos.append(f"kubectl.exe get hpa {name} -n {ns} -o yaml > {name}_hpa.txt")

        if not comandos:
            messagebox.showinfo("BACKUPS", "No se proporcionaron nombres; no se generaron comandos.")
            return

        comandos_final = "\n".join(comandos) + "\n"
        mostrar_comando(comandos_final, "BACKUPS (deploy/configmap/hpa)")



    # Botón EVENTOS
    btn_ns = ctk.CTkButton(
        frame_pods,
        text="EVENTOS",
        command=generar_comando_ns,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=10
    )
    btn_ns.grid(row=0, column=2, padx=5, pady=5, sticky="ew")





    # --- Frame contenedor ---
    frame_pods_logs = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_pods_logs.grid(row=2, column=0, columnspan=2, pady=1, sticky="ew")
    frame_pods_logs.columnconfigure(0, weight=1)
    frame_pods_logs.columnconfigure(1, weight=1)







    # Botón DELETE
    btn_eliminar_pods = ctk.CTkButton(
        frame_pods_logs,
        text="DELETE",
        command=eliminar_pods,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=130
    )
    btn_eliminar_pods.grid(row=3, column=0, padx=5, pady=5, sticky="ew")


    # --- LOGs GREP ---
    btn_logs = ctk.CTkButton(
        frame_pods_logs,
        text="LOGs GREP",
        command=generar_logs,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=145
    )
    btn_logs.grid(row=1, column=1, padx=5, pady=5, sticky="ew")


    btn_logs_sss = ctk.CTkButton(
        frame_pods_logs,
        text="LOGs",
        command=generar_logs_sss,  # << aquí llamas la función SIN grep
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=145
    )
    btn_logs_sss.grid(row=1, column=0, padx=5, pady=5, sticky="ew")


    # Botón PODs NO RUNNING
    btn_pods_no_running = ctk.CTkButton(
        frame_pods_logs,
        text="NO RUNNING",
        command=pods_no_running,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=153
    )
    btn_pods_no_running.grid(row=3, column=1, padx=5, pady=5, sticky="ew")




    # Botón ROLLOUT
    btn_rollout = ctk.CTkButton(
        frame_pods_logs,
        text="ROLLOUT",
        command=generar_rollout,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=145
    )
    btn_rollout.grid(row=2, column=0, padx=5, pady=5, sticky="ew")
    

    # Botón BACKUPS (corrigiendo el comando)
    btn_backups = ctk.CTkButton(
        frame_pods_logs,
        text="BACKUPS",
        command=exportar_backups_kubectl,   # ← ahora sí llama a la función de backups
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=145
    )
    btn_backups.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
    btn_backups.bind("<Enter>", on_enter)
    btn_backups.bind("<Leave>", on_leave)




    # Inicio de la reubicación
    # Frame para el título y los botones de CLUSTER



    # --- Frame para CLUSTER ---
    frame_cluster = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_cluster.grid(row=3, column=0, columnspan=2, pady=1, sticky="ew")
    frame_cluster.columnconfigure(0, weight=1)
    frame_cluster.columnconfigure(1, weight=1)
    frame_cluster.columnconfigure(2, weight=1)


    label_cluster = ctk.CTkLabel(frame_cluster, text="CLUSTER", font=("Arial", 12, "bold"), fg_color="#000000")
    label_cluster.grid(row=0, column=0, columnspan=3,   pady=(3, 0), sticky="ew")
    
    


    # Botón LISTAR
    btn_listar_cluster = ctk.CTkButton(
        frame_cluster,
        text="LIST",
        command=listar_cluster,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_listar_cluster.grid(row=1, column=0, padx=5, pady=(0, 5))

    # Botón INGRESAR

    btn_cluster = ctk.CTkButton(
        frame_cluster,
        text="∞",
        command=ingreso_directo_cluster,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 13, "bold")
    )

    btn_cluster.grid(row=1, column=1, padx=5, pady=(0, 5))

    # Botón INGRESAR
    btn_cluster = ctk.CTkButton(
        frame_cluster,
        text="ING",
        command=ingresar_a_cluster,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_cluster.grid(row=1, column=2, padx=5, pady=(0, 5))





    # --- Sección HPAs (debajo de CLUSTER) ---
    # Título HPAs
    label_hpas = ctk.CTkLabel(
        frame_kubectl, text="HPA", font=("Arial", 12, "bold"), fg_color="#000000"
    )
    # Lo ubicamos en la siguiente fila disponible (debajo de frame_cluster)
    label_hpas.grid(row=4, column=0, columnspan=2, pady=(3, 0), sticky="ew")

    # Frame contenedor para los 3 botones (1, 2, 3)
    frame_hpas = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_hpas.grid(row=5, column=0, columnspan=2, pady=1, sticky="ew")

    # Tres columnas para alinear 1, 2, 3 horizontalmente
    frame_hpas.columnconfigure(0, weight=4)
    frame_hpas.columnconfigure(1, weight=4)
    frame_hpas.columnconfigure(2, weight=4)


    # --- Funciones para HPAs ---
    def hpa_listar():
        """Pide namespace y genera kubectl get hpa -n <ns>."""
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        comando = f"kubectl.exe get hpa -n {ns}"
        # Mostrar y copiar usando tu helper
        mostrar_comando(comando, "Listar HPA")

    def hpa_describir():
        """Pide namespace y nombre del HPA y genera kubectl describe hpa <name> -n <ns>."""
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        hpa_name = simpledialog.askstring("HPA", "Ingresa el nombre del HPA:", parent=root)
        if not hpa_name:
            return
        comando = f"kubectl.exe describe hpa {hpa_name} -n {ns}"
        mostrar_comando(comando, "Describir HPA")





    def hpa_editar():
        """Edita el YAML del HPA específico"""
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        hpa_name = simpledialog.askstring("HPA", "Ingresa el nombre del HPA:", parent=root)
        if not hpa_name:
            return
        comando = f"kubectl.exe edit hpa {hpa_name} -n {ns}"
        mostrar_comando(comando, "Editar HPA")  # copia + ventana

    




    btn_hpa_listar = ctk.CTkButton(
            frame_hpas, text="LIST", command=hpa_listar,
            height=BUTTON_HEIGHT, corner_radius=10, font=("Arial", 11, "bold")
        )
    btn_hpa_listar.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
    btn_hpa_listar.bind("<Enter>", on_enter); btn_hpa_listar.bind("<Leave>", on_leave)



    btn_hpa_describir = ctk.CTkButton(
            frame_hpas, text="DESC", command=hpa_describir,
            height=BUTTON_HEIGHT, corner_radius=10, font=("Arial", 11, "bold")
        )
    btn_hpa_describir.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
    btn_hpa_describir.bind("<Enter>", on_enter); btn_hpa_describir.bind("<Leave>", on_leave)



    btn_hpa_editar = ctk.CTkButton(
            frame_hpas, text="EDIT", command=hpa_editar,
            height=BUTTON_HEIGHT, corner_radius=10, font=("Arial", 11, "bold")
        )
    btn_hpa_editar.grid(row=0, column=2, padx=5, pady=5, sticky="ew")
    btn_hpa_editar.bind("<Enter>", on_enter); btn_hpa_editar.bind("<Leave>", on_leave)  
           




    # Título de la sección
    label_deployment = ctk.CTkLabel(
        frame_kubectl, text="DEPLOYMENT", font=("Arial", 12, "bold"), fg_color="#000000"
    )
    label_deployment.grid(row=8, column=0, columnspan=2, pady=(3, 0), sticky="ew")

    # Frame contenedor
    frame_deployment = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_deployment.grid(row=9, column=0, columnspan=2, pady=1, sticky="ew")

    # Tres columnas: lados ligeramente más anchos que el centro
    frame_deployment.columnconfigure(0, weight=4)  # LISTAR
    frame_deployment.columnconfigure(1, weight=4)  # DESCRIBIR
    frame_deployment.columnconfigure(2, weight=4)  # EDITA


    

    # Botón LISTAR
    def listar_deployment():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        comando = f"kubectl.exe get deployment -n {ns}"
        mostrar_comando(comando, "Listar Deployment")  # abre ventana + copia al portap

   

    # Botón LISTAR
    btn_listar_d = ctk.CTkButton(
        frame_deployment,
        text="LIST",
        command=listar_deployment,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_listar_d.grid(row=0, column=0, padx=5, pady=5)

    

    # Botón DESCRIBIR
    def describir_deployment():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        name = simpledialog.askstring("Deployment", "Ingresa el nombre del deployment:", parent=root)
        if not name:
            return
    
        # Orden recomendado: kubectl.exe describe deployment <name> -n <ns>
        comando = f"kubectl.exe describe deployment {name} -n {ns}"
        mostrar_comando(comando, "Describir Deployment")  # abre ventana + copia al portapapeles
    
    

    # Botón DESCRIBIR
    btn_describir_d = ctk.CTkButton(
        frame_deployment,
        text="DESC",
        command=describir_deployment,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_describir_d.grid(row=0, column=1, padx=5, pady=5)


    def deployment_editar():
        """
        Edita el YAML del deployment: kubectl.exe edit deployment <name> -n <ns>
        """
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        dep_name = simpledialog.askstring("Deployment", "Ingresa el nombre del deployment:", parent=root)
        if not dep_name:
            return

        comando = f"kubectl.exe edit deployment {dep_name} -n {ns}"
        mostrar_comando(comando, "Editar Deployment")  # copia + ventana

    btn_deploy_editar = ctk.CTkButton(
        frame_deployment,  # usa el frame de tu sección DEPLOYMENT
        text="EDIT",
        command=deployment_editar,
        height=BUTTON_HEIGHT, corner_radius=10, font=("Arial", 11, "bold")
    )
    btn_deploy_editar.grid(row=0, column=2, padx=5, pady=5, sticky="ew")  # ajusta la fila/columna según tu layout
    btn_deploy_editar.bind("<Enter>", on_enter)



    

    # Título de la sección CONFIG MAP
    label_configmap = ctk.CTkLabel(
        frame_kubectl, text="CONFIG MAP", font=("Arial", 12, "bold"), fg_color="#000000"
    )
    label_configmap.grid(row=10, column=0, columnspan=2, pady=(3, 0), sticky="ew")

    # Frame contenedor para los botones
    frame_configmap = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_configmap.grid(row=11, column=0, columnspan=2, pady=1, sticky="ew")

    # Configurar 3 columnas (lados un poco más anchos que el centro)
    frame_configmap.columnconfigure(0, weight=1)  # LISTAR
    frame_configmap.columnconfigure(1, weight=1)  # DESCRIBIR
    frame_configmap.columnconfigure(2, weight=1)  # EDITAR



    def listar_configmap():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        comando = f"kubectl.exe get configmaps -n {ns}"
        mostrar_comando(comando, "Listar ConfigMap")  # abre ventana + copia al portapapeles

    

    # Botón LISTAR
    btn_listar_c = ctk.CTkButton(
        frame_configmap,
        text="LIST",
        command=listar_configmap,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_listar_c.grid(row=0, column=0, padx=5, pady=5)

    

    def describir_configmap():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        name = simpledialog.askstring("ConfigMap", "Ingresa el nombre del ConfigMap:", parent=root)
        if not name:
            return
        comando = f"kubectl.exe describe configmap {name} -n {ns}"
        mostrar_comando(comando, "Describir ConfigMap")

    

    # Botón DESCRIBIR
    btn_describir_c = ctk.CTkButton(
        frame_configmap,
        text="DESC",
        command=describir_configmap,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_describir_c.grid(row=0, column=1, padx=5, pady=5)





    def editar_configmap():
        ns = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not ns:
            return
        name = simpledialog.askstring("ConfigMap", "Ingresa el nombre del ConfigMap:", parent=root)
        if not name:
            return
        comando = f"kubectl.exe edit configmap {name} -n {ns}"
        mostrar_comando(comando, "Editar ConfigMap")





    # NUEVO: Botón EDITAR (solo namespace)
    btn_editar_c = ctk.CTkButton(
        frame_configmap,
        text="EDIT",
        command=editar_configmap,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_editar_c.grid(row=0, column=2, padx=5, pady=5, sticky="ew")






    # Título EXPORTAR LOGS
    label_exportlogs = ctk.CTkLabel(frame_kubectl, text="EXPORTAR LOGS", font=("Arial", 12, "bold"), fg_color="#000000")
    label_exportlogs.grid(row=12, column=0, columnspan=2, pady=(3, 0), sticky="ew")
    

    # Frame contenedor para los botones
    frame_cmds = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_cmds.grid(row=13, column=0, columnspan=2, pady=(5, 10), sticky="ew")

    # Configurar columnas para centrar los botones
    frame_cmds.columnconfigure(0, weight=1)
    frame_cmds.columnconfigure(1, weight=1)


    
    
    def generar_bash_logs_grep():
        pods_input = simpledialog.askstring("Pods", "Pega la salida de 'kubectl get pods':", parent=root)
        if not pods_input:
            return
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        pod_lines = pods_input.strip().splitlines()
        namespace = namespace_input.strip()

        nombres_pods = []
        for line in pod_lines:
            partes = line.strip().split()
            if partes:
                nombres_pods.append(partes[0])

        pods_str = " \\\n    ".join(nombres_pods)
        grep_expr = (
            "error|failed|Failed|TIMEOUT|insufficient|Exception|unsupported|stopped|exception|statuscode|ready|fatal|peering|failing|undefined|url|messageid|database|ssl|"
            "detected|unable|Unable|certificate|certificado|certificates|unknown|authorized|status|504|500|GATEWAY_TIMEOUT|rejected|"
            "fatal|GATEWAY|TIMEOUT|KEYSTORE|null|RBAC|denied|SSL|ssl|INVALIDA|invalida|secret|Error|error|ERROR|conficts|"
            "refused|REFUSED|jwk|JWK|jwt|JWT|Server Error|not found|invalid|ready"
        )

        bash_script = f"""for pod in {pods_str} ; do
        echo "Logs for pod: $pod"
        kubectl logs -n {namespace} $pod | grep -i -E '{grep_expr}' > $pod.txt
    done"""


        ventana_bash = ctk.CTkToplevel(root)
        ventana_bash.transient(root)
        ventana_bash.lift()
        ventana_bash.focus_force()
        ventana_bash.title("Script Bash para Logs con GREP")
        ventana_bash.geometry("800x400")
        ventana_bash.configure(fg_color="black")  # ← fondo negro visible

        text_widget = CTkTextbox(ventana_bash, wrap="word", font=("Consolas", 10))
        text_widget.pack(expand=True, fill="both", padx=10, pady=5)
        text_widget.insert("1.0", bash_script)
        text_widget.configure(state="normal")

        boton_copiar = ctk.CTkButton(
            ventana_bash,
            text="Copiar al portapapeles",
            command=lambda: copiar_comando(bash_script),
            font=("Arial", 11, "bold")
        )
        boton_copiar.pack(pady=5)


        # Copiar al portapapeles automáticamente
        ventana_bash.clipboard_clear()
        ventana_bash.clipboard_append(bash_script)
        ventana_bash.update()
        messagebox.showinfo("Copiado", "El script ha sido copiado al portapapeles.")


    
    
    
    
    
    def exportar_logs_kubectl():
        pods_input = simpledialog.askstring("Pods", "Pega la salida de 'kubectl get pods':", parent=root)
        if not pods_input:
            return
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        pod_lines = pods_input.strip().splitlines()
        namespace = namespace_input.strip()
        comandos = []

        for line in pod_lines:
            partes = line.strip().split()
            if partes:
                nombre_pod = partes[0]
                comando = f"kubectl logs -n {namespace} {nombre_pod} > {nombre_pod}.txt"
                comandos.append(comando)

        comandos_final = "\n".join(comandos) + "\n"

        ventana_comandos = ctk.CTkToplevel(root)
        ventana_comandos.transient(root)
        ventana_comandos.lift()
        ventana_comandos.focus_force()
        ventana_comandos.title("Comandos Generados")
        ventana_comandos.geometry("800x400")
        ventana_comandos.configure(fg_color="black")

        text_widget = CTkTextbox(ventana_comandos, wrap="word", font=("Consolas", 10))
        text_widget.pack(expand=True, fill="both", padx=10, pady=5)
        text_widget.insert("1.0", comandos_final)
        text_widget.configure(state="normal")

        boton_copiar = ctk.CTkButton(
            ventana_comandos,
            text="Copiar al portapapeles",
            command=lambda: copiar_comando(comandos_final),
            font=("Arial", 11, "bold")
        )
        boton_copiar.pack(pady=5)


        # Copiar al portapapeles automáticamente
        copiar_comando(comandos_final)


        # Configurar columnas del frame para que se distribuyan equitativamente
    frame_cmds.columnconfigure(0, weight=1)
    frame_cmds.columnconfigure(1, weight=1)


    #Botón CON GREP
    btn_cmd3 = ctk.CTkButton(
        frame_cmds,
        text="CON GREP",
        command=generar_bash_logs_grep,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_cmd3.grid(row=0, column=0, padx=5, pady=0)

    # Botón SIN GREP
    btn_cmd4 = ctk.CTkButton(
        frame_cmds,
        text="SIN GREP",
        command=exportar_logs_kubectl,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_cmd4.grid(row=0, column=1, padx=5, pady=0)



    label_cloudwatch = ctk.CTkLabel(frame_kubectl, text="EKS LOGs INSIGHTS", font=("Arial", 12, "bold"), fg_color="#000000")
    label_cloudwatch.grid(row=14, column=0, columnspan=2, pady=(3, 0), sticky="ew")
    
    # Frame contenedor para los botones
    frame_cloudwatch = ctk.CTkFrame(frame_kubectl, fg_color="#000000")
    frame_cloudwatch.grid(row=15, column=0, columnspan=2, pady=1, sticky="ew")

    # Configurar columnas para centrar los botones
    frame_cloudwatch.columnconfigure(0, weight=1)
    
    def generar_query_cloudwatch():
        pods_input = simpledialog.askstring("Pods", "Ingresa los nombres de los pods (puedes pegar la salida de 'kubectl get pods'):", parent=root)
        if not pods_input:
            return
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return
        pod_lines = pods_input.strip().splitlines()
        pods = [f'"{line.split()[0]}"' for line in pod_lines if line.strip()]
        namespace = namespace_input.strip()
        pods_string = ", ".join(pods)
        query = f"""
fields @timestamp, @message, kubernetes.pod_name
| filter kubernetes.namespace_name = "{namespace}"
| filter kubernetes.pod_name in [{pods_string}] and log like /error|failed|Failed|TIMEOUT|unsupported|insufficient|Exception|exception|statuscode|ready|fatal|peering|failing|undefined|url|messageid|database|ssl|detected|unable|Unable|certificate|certificado|authorized|certificates|unknown|status|504|500|GATEWAY_TIMEOUT|rejected|fatal|GATEWAY|TIMEOUT|KEYSTORE|null|RBAC|denied|SSL|ssl|INVALIDA|invalida|secret|Error|error|ERROR|conficts|refused|REFUSED|jwk|JWK|jwt|JWT|Server Error|not found|invalid|ready/
| sort @timestamp desc
| limit 10000
"""
        mostrar_comando(query.strip(), "CloudWatch Query")
        
        
        
    # Botón LOGs CON GREP
    btn_logs_grep = ctk.CTkButton( 
        frame_cloudwatch,
        text="GREP 'YA DEFINIDOS'",
        command=generar_query_cloudwatch,
        height=BUTTON_HEIGHT,
        corner_radius=8,
        font=("Arial", 11, "bold"),
        width=10
    )
    btn_logs_grep.grid(row=0, column=0, padx=5, pady=5)


    def generar_query_cloudwatch_conteo():
        
        pods_input = simpledialog.askstring("Pods", "Pega la salida de 'kubectl get po -n <namespace>':", parent=root)
        if not pods_input:
            return
        
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return



        error_input = simpledialog.askstring("Palabra clave", "Ingresa la palabra clave o error a contar:", parent=root)
        if not error_input:
            return

        pod_lines = pods_input.strip().splitlines()
        pods = [f'"{line.split()[0]}"' for line in pod_lines if line.strip()]
        pods_string = ", ".join(pods)

        query_conteo = f"""
    filter kubernetes.namespace_name = "{namespace_input}"
    | filter kubernetes.pod_name in [{pods_string}] and log like /(?i){error_input}/
    | stats count(*) as Error by kubernetes.pod_name, kubernetes.namespace_name
    | sort Error desc
    """
        mostrar_comando(query_conteo.strip(), "CloudWatch Conteo por Palabra Clave")

  
        
        
        
    # Botón CONTEO ERRORES
    btn_conteo_errores = ctk.CTkButton(
        frame_cloudwatch,
        text="CONTEO PODs ESPECÍFICOS",
        command=generar_query_cloudwatch_conteo,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=10
    )
    btn_conteo_errores.grid(row=2, column=0, padx=5, pady=5)

    def generar_query_grep_palabra_clave():
        pods_input = simpledialog.askstring("Pods", "Pega la salida de 'kubectl get po -n <namespace>':", parent=root)
        if not pods_input:
            return

        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        error_input = simpledialog.askstring("Palabra clave", "Ingresa la palabra clave o error a buscar:", parent=root)
        if not error_input:
            return

        pod_lines = pods_input.strip().splitlines()
        pods = [f'"{line.split()[0]}"' for line in pod_lines if line.strip()]
        namespace = namespace_input.strip()
        pods_string = ", ".join(pods)

        query = f"""
    fields @timestamp, @message, kubernetes.pod_name
    | filter kubernetes.namespace_name = "{namespace}"
    | filter kubernetes.pod_name in [{pods_string}] and log like /{error_input}/
    | stats count(*) as Error by kubernetes.pod_name, kubernetes.namespace_name
    | limit 10000
    """
        mostrar_comando(query.strip(), "CloudWatch GREP PALABRA CLAVE")

    btn_grep_palabra_clave = ctk.CTkButton(
        frame_cloudwatch,
        text="GREP 'ERROR ESPECÍFICO'",
        command=generar_query_grep_palabra_clave,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=10
    )
    btn_grep_palabra_clave.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
    
    def generar_query_conteo_por_namespace():
        namespace_input = simpledialog.askstring("Namespace", "Ingresa el Namespace:", parent=root)
        if not namespace_input:
            return

        error_input = simpledialog.askstring("Palabra clave", "Ingresa la palabra clave o error a contar:", parent=root)
        if not error_input:
            return

        query_conteo = f"""
    filter kubernetes.namespace_name = "{namespace_input}"
    | filter log like /(?i){error_input}/
    | stats count(*) as Error by kubernetes.pod_name, kubernetes.namespace_name
    | sort Error desc
    """
        mostrar_comando(query_conteo.strip(), "CloudWatch Conteo por Namespace")
    
    btn_conteo_namespace = ctk.CTkButton(
    frame_cloudwatch,
    text="CONTEO POR NAMESPACE",
    command=generar_query_conteo_por_namespace,
    height=BUTTON_HEIGHT,
    corner_radius=10,
    font=("Arial", 11, "bold"),
    width=10
    )
    btn_conteo_namespace.grid(row=4, column=0, padx=5, pady=5, sticky="ew")
    
    
    def generar_query_por_ips():
        ip_input = simpledialog.askstring("IPs", "Ingresa las IPs separadas por coma (pueden tener guiones):", parent=root)
        if not ip_input:
            return

        # Convertir IPs con guiones a puntos
        raw_ips = [ip.strip().replace("-", ".") for ip in ip_input.split(",") if ip.strip()]
        if not raw_ips:
            return

        condiciones = []
        for ip in raw_ips:
            condiciones.append(f"srcAddr = '{ip}'")
            condiciones.append(f"dstAddr = '{ip}'")

        filtro = " or ".join(condiciones)

        query = f"""
    fields @timestamp, srcAddr, dstAddr, srcPort, dstPort, action, bytes/1024, logStatus
    | filter {filtro}
    | stats count(*) as pktCount by srcAddr, dstAddr, dstPort, action
    | sort pktCount desc
    | limit 10000
    """
        mostrar_comando(query.strip(), "CloudWatch IPs (OR con guiones convertidos)")


    btn_ips_origen_destino = ctk.CTkButton(
    frame_cloudwatch,
    text="FILTRO BÚSQUEDA DE IPs",
    command=generar_query_por_ips,
    height=BUTTON_HEIGHT,
    corner_radius=10,
    font=("Arial", 11, "bold")
    )
    btn_ips_origen_destino.grid(row=5, column=0, padx=5, pady=5, sticky="ew")
    
    
        
    # ===============================
    # CERTIFICADOS
    # ===============================

    frame_certificados = ctk.CTkFrame(frame_cloudwatch, fg_color="#000000")
    frame_certificados.grid(row=6, column=0, padx=5, pady=(12, 5), sticky="ew")

    # el frame de certificados maneja SUS columnas
    frame_certificados.columnconfigure(0, weight=1)

    # ---- título ----
    label_certificados = ctk.CTkLabel(
        frame_certificados,
        text="CERTIFICADOS",
        font=("Arial", 12, "bold"),
        text_color="white"
    )
    label_certificados.grid(
        row=0, column=0, columnspan=2, pady=(0, 6)
    )


    # ---- frame interno para botones de certificados ----
    frame_certificados_botones = ctk.CTkFrame(
        frame_certificados,
        fg_color="#000000"
    )
    frame_certificados_botones.grid(
        row=1, column=0, columnspan=1, sticky="ew"
    )


    frame_certificados_botones.columnconfigure(0, weight=0)
    frame_certificados_botones.columnconfigure(1, weight=0)
    frame_certificados_botones.columnconfigure(2, weight=0)




    btn_decode = ctk.CTkButton(
        frame_certificados_botones,
        text="DECODE",
        width=76,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        command=abrir_decoder_certificado
    )
    btn_decode.grid(row=0, column=0, padx=5)
    
    btn_info = ctk.CTkButton(
        frame_certificados_botones,
        text="I",
        command=abrir_info_certificado,
        width=28,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold")
    )
    btn_info.grid(row=0, column=1, padx=5)


        # ---- botón CODIFICAR ----
    btn_secret = ctk.CTkButton(
        frame_certificados_botones,
        text="SECRET",
        width=76,
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        command=abrir_encoder_certificado,
    )
    btn_secret.grid(row=0, column=2, padx=5)






            
def copiar_script(texto):
    """Copia el texto dado al portapapeles y muestra un mensaje."""
    root.clipboard_clear()
    root.clipboard_append(texto)
    root.update()
    messagebox.showinfo("Comando Copiado", "El comando fué copiado.", parent=root)



# === AWS Support: Generador de comando create-case (solo selecciona workload) ===

WORKLOADS_CMD = {
    "1": "INTEROPERABILIDAD",
    "2": "SVP (Sucursal Virtual Personas)",
    "3": "SUPER APP (MI BANCOLOMBIA)",
    "4": "SVN (Sucursal Virtual Negocios)",
}


def _remover_linea_teams_si_vacio(texto_body: str, teams_url: str) -> str:
    """
    Si no se proporcionó TEAMS_URL, removemos la línea 'URL Sesión de TEAMS: ...'
    para que el body no quede con un placeholder vacío.
    """
    if teams_url.strip():
        return texto_body
    lineas = texto_body.splitlines()
    lineas_filtradas = [l for l in lineas if not l.strip().startswith("URL Sesión de TEAMS:")]
    return "\n".join(lineas_filtradas)

def construir_body_support(opcion: str) -> str:
    """
    Devuelve el cuerpo (communication-body) según el workload seleccionado.
    No pedimos más datos: dejamos un placeholder TEAMS_URL para que puedas
    editarlo rápido antes/equiv. después de pegar el comando en la CLI.
    """
    if opcion == "1":
        return dedent("""\
            Nombre del workload: INTEROPERABILIDAD
            URL Sesión de TEAMS: ${TEAMS_URL}
            Regiones impactadas: us-east-1
            Cuenta(s) AWS: IntegracionOutpostsPDN (010438487213)
            Servicio de AWS afectado: EKS
            Servicios de AWS adicionales u otros sistemas impactados: En investigación
            ARN(s) de los recursos afectados: En investigación
            Descripción del impacto al negocio: El incidente afecta funcionalidades esenciales del ecosistema financiero del banco, lo que compromete la disponibilidad de servicios que requieren alta estabilidad y tiempos de respuesta garantizados
        """)
    elif opcion == "2":
        return dedent("""\
        Nombre del workload: SVP (Sucursal Virtual Personas)
        URL Sesión de TEAMS: ${TEAMS_URL}
        Regiones impactadas: us-east-1
        Cuenta(s) AWS: CanalPersonasPDN (888862637920)
        Servicio de AWS afectado: EKS
        Servicios de AWS adicionales u otros sistemas impactados: En investigación
        ARN(s) de los recursos afectados: En investigación
        Descripción del impacto al negocio: Existe un aumento significativo de operaciones fallidas en los sistemas del banco, lo cual indica un impacto generalizado en la capacidad transaccional
        """)
    elif opcion == "3":
        return dedent("""\
            Nombre del workload: SUPER APP (MI BANCOLOMBIA)
            URL Sesión de TEAMS: ${TEAMS_URL}
            Regiones impactadas: us-east-1
            Cuenta(s) AWS: CanalPersonasPDN (888862637920)
            Servicio de AWS afectado: EKS
            Servicios de AWS adicionales u otros sistemas impactados: En investigación
            ARN(s) de los recursos afectados: En investigación
            Descripción del impacto al negocio: Se han identificado múltiples reportes y quejas de clientes debido a la interrupción o lentitud del servicio, lo que evidencia un impacto masivo
        """)
    else:  # "4"
        return dedent("""\
            Nombre del workload: SVN (Sucursal Virtual Negocios)
            URL Sesión de TEAMS: ${TEAMS_URL}
            Regiones impactadas: us-east-1
            Cuenta(s) AWS: CanalNegociosPDN (683418280019)
            Servicio de AWS afectado: EKS
            Servicios de AWS adicionales u otros sistemas impactados: En investigación
            ARN(s) de los recursos afectados: En investigación
            Descripción del impacto al negocio: Existe un aumento significativo de operaciones fallidas en los sistemas del banco, lo cual indica un impacto generalizado en la capacidad transaccional
        """)
        

def generar_comando_aws_support_cli():
    """
    Abre prompts para elegir el workload (1-4) y, opcionalmente, un enlace de Teams.
    - Si no hay enlace, igual genera el comando y quita la línea 'URL Sesión de TEAMS:' del body.
    - Muestra el snippet en ventana y lo copia automáticamente (usa mostrar_comando()).
    """
    opciones_texto = (
        "Selecciona el workload:\n\n"
        " 1) INTEROPERABILIDAD\n"
        " 2) SVP (Sucursal Virtual Personas)\n"
        " 3) SUPER APP (MI BANCOLOMBIA)\n"
        " 4) SVN (Sucursal Virtual Negocios)\n\n"
        "Ingresa 1, 2, 3 o 4:"
    )
    opcion = simpledialog.askstring("AWS Support", opciones_texto, parent=root)
    if not opcion or opcion.strip() not in WORKLOADS_CMD:
        messagebox.showwarning("Aviso", "Selección inválida o cancelada.")
        return
    opcion = opcion.strip()

    # Enlace de Teams (opcional)
    agregar_teams = messagebox.askyesno(
        "Enlace de Teams (opcional)",
        "¿Deseas agregar un enlace de reunión de Teams al caso?",
        parent=root
    )
    teams_url = ""
    if agregar_teams:
        teams_url = simpledialog.askstring(
            "Teams URL (opcional)",
            "Pega el enlace de Teams (puedes dejarlo vacío y se omitirá):",
            parent=root
        ) or ""
    teams_url = teams_url.strip()

    # Variables base del comando
    SERVICE_CODE = "service-incident-detection-and-response"
    CATEGORY_CODE = "active-incident"
    SEVERITY = "critical"
    REGION = "us-east-1"  # La API de AWS Support opera en us-east-1
    subject = f"AWS IDR – Active Incident {WORKLOADS_CMD[opcion]}"

    # Construcción del body
    body_base = construir_body_support(opcion)
    body_inyectado = body_base.replace("${TEAMS_URL}", teams_url if teams_url else "")
    body_final = _remover_linea_teams_si_vacio(body_inyectado, teams_url)

    # CC
    cc_line = ""
    if CC_EMAILS_PREDEFINIDOS:
        cc_joined = " ".join(f'"{e}"' for e in CC_EMAILS_PREDEFINIDOS)
        cc_line = f'    --cc-email-addresses {cc_joined} \\\n'

    # === Snippet bash (misma UX, con fixes) ===
    comando = f"""# === AWS Support create-case (Display Id Inmediato) ===
# Seleccionado: {WORKLOADS_CMD[opcion]}
TEAMS_URL="{teams_url}"  # (opcional)
SERVICE_CODE="{SERVICE_CODE}"
CATEGORY_CODE="{CATEGORY_CODE}"
SEVERITY="{SEVERITY}"
REGION="{REGION}"   # La API de AWS Support opera en us-east-1
SUBJECT="{subject}"

BODY=$(cat <<'EOF'
{body_final}
EOF
)

# --- Crear caso y capturar caseId (interno de API) ---
CASE_ID=$(
  aws support create-case \\
    --subject "$SUBJECT" \\
    --service-code "$SERVICE_CODE" \\
    --category-code "$CATEGORY_CODE" \\
    --severity-code "$SEVERITY" \\
    --issue-type technical \\
    --communication-body "$BODY" \\
{cc_line}    --language es \\
    --region "$REGION" \\
    --output json \\
    --query 'caseId' \\
    --no-cli-pager | tr -d '"'
)

if [ -z "$CASE_ID" ] || [ "$CASE_ID" = "null" ]; then
  echo "❌ No se obtuvo caseId. Revisa permisos/plan de soporte y parámetros."
  exit 1
fi

# --- Resolver displayId (número visible en el Centro de soporte) ---
DISPLAY_ID=$(
  aws support describe-cases \\
    --case-id-list "$CASE_ID" \\
    --include-resolved-cases \\
    --region "$REGION" \\
    --output text \\
    --query 'cases[0].displayId' \\
    --no-cli-pager
)
echo ""
echo ""
echo "============================================================"
echo "✅ ===============CASO CREADO CORRECTAMENTE=============== ✅"
echo "============================================================"
echo ""
echo " caseId    : $CASE_ID"     # Interno de la API
echo " displayId : $DISPLAY_ID"  # Número visible en la consola de Soporte AWS
"""


    # Saneamos posibles entidades HTML que a veces se cuelan en el copy/paste
    # (doble unescape por si el texto llega doblemente escapado)
    comando = unescape(unescape(comando))
    
    # Mostrar y copiar el snippet como ya haces en tu app
    mostrar_comando(comando, "AWS Support · create-case")
    





def mostrar_script():
    """
    Muestra la ventana de scripts. Si ya está abierta, la enfoca y la reposiciona.
    """
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal
    
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "NUEVOS SCRIPTS":
            ventana.geometry(f"+{nueva_x}+{y}")
            ventana.lift()
            ventana.focus_force()
            return #

    ventana_script = ctk.CTkToplevel(root)
    ventana_script.title("NUEVOS SCRIPTS")
    ventanas_hijas.append(ventana_script)
    ventana_script.transient(root)
    ventana_script.geometry(f"235x580+{nueva_x}+{y}")
    ventana_script.configure(fg_color="#000000")  # ← ahora sí está completa

    # Crear el frame contenedor
    frame_script = ctk.CTkFrame(ventana_script, fg_color="black")
    frame_script.pack(expand=True, padx=5, pady=5)
    
        
    # Lista de textos para los botones
    button_texts = [("GOKU", "~/Documents/goku"),
                    ("INICIO", "~/Documents/inicio"),
                    ("CASO AWS DISPO", "CASO AWS DISPO"),
                    ("CASO AWS NORMAL", "CASO AWS NORMAL"),
                    ("SCRIPT4", "SCRIPT4"),
                    ("SCRIPT5", "SCRIPT5")]

    for text, texto_a_copiar in button_texts:
        if text == "CASO AWS DISPO":
            # <- Generador dinámico del comando AWS Support
            btn = ctk.CTkButton(
                frame_script,
                text=text,
                command=generar_comando_aws_support_cli,
                height=BUTTON_HEIGHT, corner_radius=10,
                font=("Arial", 11, "bold")
            )
        else:
            btn = ctk.CTkButton(
                frame_script,
                text=text,
                command=lambda t=texto_a_copiar: copiar_script(t),
                height=BUTTON_HEIGHT, corner_radius=10,
                font=("Arial", 11, "bold")
            )
        btn.pack(pady=1, fill="x")
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

# Configuración de la ventana principal
root = ctk.CTk()
root.title("by PINKY")
root.geometry("235x580")
root.configure(fg_color="black")  # Un gris oscuro uniforme
root.resizable(False, False)

def actualizar_posicion_ventanas_hijas(event):
    """Actualiza la posición de las ventanas hijas cuando la ventana principal se mueve."""
    global ventanas_hijas
    for ventana_hija in ventanas_hijas:
        if ventana_hija.winfo_exists():
            # Obtiene la posición de la ventana principal
            x = root.winfo_x()
            y = root.winfo_y()
            # Calcula la nueva posición de la ventana hija (a la derecha de la principal)
            ancho_principal = root.winfo_width() #
            nueva_x = x + ancho_principal
            # Ajusta la geometría de la ventana hija
            ventana_hija.geometry(f"+{nueva_x}+{y}")
    # Limpia la lista de ventanas que ya no existen
    ventanas_hijas = [v for v in ventanas_hijas if v.winfo_exists()]

# Vincula el evento de configuración de la ventana principal a la función de actualización
root.bind("<Configure>", actualizar_posicion_ventanas_hijas)

# Estilo para los botones
style = ttk.Style()
style.configure("TButton", background="white", foreground="black", font=("Arial", 11, "bold"))

# Frame para el título y los botones de DOCUMENTACIÓN
frame_documentacion = ctk.CTkFrame(root, fg_color="#000000")  # azul oscuro
frame_documentacion.pack(pady=0)

label_titulo = ctk.CTkLabel(frame_documentacion, text="DOCUMENTACIÓN", font=("Arial", 12, "bold"), fg_color="#000000")
label_titulo.pack(pady=0)

frame_botones_doc = ctk.CTkFrame(frame_documentacion, fg_color="#000000")
frame_botones_doc.pack(pady=(1, 5))

btn_crq = ctk.CTkButton(frame_botones_doc, text="CRQ", command=iniciar_proceso_crq, height=BUTTON_HEIGHT, width=55, corner_radius=10, font=("Arial", 11, "bold"))
btn_crq.pack(side=tk.LEFT, padx=5)

btn_task = ctk.CTkButton(frame_botones_doc, text="TASK", command=iniciar_proceso_task, height=BUTTON_HEIGHT, width=55, corner_radius=10, font=("Arial", 11, "bold"))
btn_task.pack(side=tk.LEFT, padx=5)

btn_pods = ctk.CTkButton(frame_botones_doc, text="PODS", command=iniciar_proceso_pods, height=BUTTON_HEIGHT, width=55, corner_radius=10, font=("Arial", 11, "bold"))
btn_pods.pack(side=tk.LEFT, padx=5)
btn_pods.bind("<Enter>", on_enter)
btn_pods.bind("<Leave>", on_leave)

# Frame agrupado para EVENTO / INCIDENTE, MONGO, CIBER e INFO CRQs , fg_color="#000000")
frame_evento = ctk.CTkFrame(root, fg_color="#000000")
frame_evento.pack(pady=1)

# Botón EVENTO / INCIDENTE (se mantiene igual)
btn_evento = ctk.CTkButton(frame_evento, text="EVENTO / INCIDENTE", command=generar_evento_incidente, font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, width=100, corner_radius=10)
btn_evento.pack(pady=1)

# Nuevo título "OTROS"
label_otros = ctk.CTkLabel(frame_evento, text="OTROS", font=("Arial", 12, "bold"), fg_color="#000000")
label_otros.pack(pady=(3, 0))

# Nuevo frame para agrupar MONGO, CIBER e INFO CRQs
frame_otros = ctk.CTkFrame(frame_evento, fg_color="#000000")
frame_otros.pack(pady=1)

frame_mongo_cloud = ctk.CTkFrame(frame_otros, fg_color="#000000")
frame_mongo_cloud.pack(pady=1)

btn_cloudshell   = ctk.CTkButton(frame_mongo_cloud, text="CLOUDSHELL / MONGO", command=mostrar_mongo,
                          font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, width=65, corner_radius=10)
btn_cloudshell.pack(side=tk.LEFT, padx=5)

# Subframe para CIBER e INFO CRQs
frame_ciber_info = ctk.CTkFrame(frame_otros, fg_color="#000000")
frame_ciber_info.pack(pady=1)

btn_respuesta_ciber = ctk.CTkButton(frame_ciber_info, text="CIBER", command=generar_respuesta_ciber, font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, width=70, corner_radius=10)
btn_respuesta_ciber.pack(side=tk.LEFT, padx=5)

btn_ha_info = ctk.CTkButton(frame_ciber_info, text="INFO CRQs", command=generar_ha_info, font=("Arial", 11, "bold"), height=BUTTON_HEIGHT, width=70, corner_radius=10)
btn_ha_info.pack(side=tk.LEFT, padx=5)
btn_ha_info.bind("<Enter>", on_enter)
btn_ha_info.bind("<Leave>", on_leave)






# Frame para el título y el botón de KUBECTL
frame_kubectl = ctk.CTkFrame(root, fg_color="#000000")
frame_kubectl.pack(pady=1, fill="x", padx=20)
frame_kubectl.columnconfigure(0, weight=1)

label_kubectl = ctk.CTkLabel(frame_kubectl, text="KUBECTL", font=("Arial", 12, "bold"), fg_color="#000000")
label_kubectl.grid(row=0, column=0,   pady=(3, 0), sticky="ew")

btn_kubectl = ctk.CTkButton(
    frame_kubectl,
    text="GENERADOR COMANDOS",
    command=generar_comando_kubectl,
    height=BUTTON_HEIGHT,
    corner_radius=10,
    width=38,
    font=("Arial", 11, "bold")
)
btn_kubectl.grid(row=1, column=0, padx=10, pady=0)
btn_kubectl.bind("<Enter>", on_enter)
btn_kubectl.bind("<Leave>", on_leave)



PIPELINES_DATA = {
    1: {
        "nombre": "Escalar Pods a Demanda EKS",
        "botones": [
            {"texto": "DOC", "url": "https://dev.azure.com/GrupoBancolombia/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355419/Escalar-Pods-a-Demanda-en-EKS"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=19554"}
        ]
    },
    2: {
        "nombre": "Administrar Recursos EKS",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355323/Administrar-Recursos-EKS"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnologia/_build?definitionId=10779"}
        ]
    },
    3: {
        "nombre": "Eliminar Stacks",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355399/Eliminar-Cloudformation-Stacks"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnologia/_build?definitionId=9851&_a=summary"}
        ]
    },
    4: {
        "nombre": "Continue Update Rollback",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/446089/Continue-Update-Rollback"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=24005&_a=summary"}
        ]
    },
    5: {
        "nombre": "Sembrado de Secretos",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/411094/Sembrado-de-secretos-en-secret-manager"},
            {"texto": "Encry", "url": "https://storesecret.apps.bancolombia.com/"},
            {"texto": "Sem", "url": "https://storesecret.apps.bancolombia.com/"}
        ]
    },
    6: {
        "nombre": "Sembrar/Rotar Secretos",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/411094/Sembrado-de-secretos-en-secret-manager"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=34403&_a=summary"}
        ]
    },
    7: {
        "nombre": "Eliminar Objetos/Versiones S3",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355403/Eliminar-Objetos-en-Bucket-S3"},
            {"texto": "PIPELINE", "url": "https://dev.azure.com/GrupoBancolombia/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=16206&_a=summary"}
        ]
    },
    8: {
        "nombre": "Encendido/Apagado EC2 y RDS",
        "botones": [
            {"texto": "DOC", "url": "https://dev.azure.com/GrupoBancolombia/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355328/Administrar-encendido-o-apagado-EC2-y-RDS"},
            {"texto": "AUTOMATIZACIÓN", "url": "https://apps.powerapps.com/play/e/6bdfe354-f250-e0e7-941d-103fc5c5001d/a/95e9860e-aabc-4a01-b8f6-c879dbc8b816?tenantId=b5e244bd-c492-495b-8b10-61bfd453e423&hint=d2e171e8-8dbc-42c3-a3a6-50dce250e329&sourcetime=1747376550236"}
        ]
    },
    9: {
        "nombre": "Start/Stop/Reboot EC2",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355412/Encender-Apagar-o-Reiniciar-Instancias-EC2"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=10204"}
        ]
    },
    10: {
        "nombre": "Remover Cert ACM/WAF Imperva",
        "botones": [
            {"texto": "DOC", "url": "https://dev.azure.com/GrupoBancolombia/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355498/Remover-Certificados-Digitales-en-ACM-y-WAF-Imperva"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=16193"}
        ]
    },
    11: {
        "nombre": "Revocar CertPipe/Priv ACM-PCA",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355513/Revocar-Certificados-Digitales-en-ACM-PCA"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=14951"}
        ]
    },    
    12: {
        "nombre": "Perfiles a Demanda",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355457/Obtener-Permisos-a-Demanda-en-Consola-AWS-(V2)"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=18984&_a=summary"}
        ]
    },
    13: {
        "nombre": "SSM a Demanda",
        "botones": [
            {"texto": "DOC", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355463/Permisos-a-Demanda-AWS-(Session-Manager)"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=21231&_a=summary"}
        ]
    },
    14: {
        "nombre": "Pending",
        "botones": [
            {"texto": "DOC", "url": "N/A"},
            {"texto": "PIPELINE", "url": "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_build?definitionId=18984&_a=summary"}
        ]
    }
}


def mostrar_pipelines():
    # Obtener posición de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal

    # Crear ventana PIPELINES
    ventana = ctk.CTkToplevel(root)
    ventana.title("PIPELINES")
    ventana.geometry(f"235x580+{nueva_x}+{y}")
    ventana.configure(fg_color="#000000")
    ventana.transient(root)

    ventanas_hijas.append(ventana)

    # =========================
    # Canvas + Scrollbar
    # =========================
    canvas = tk.Canvas(ventana, bg="black", highlightthickness=0)
    scrollbar = ttk.Scrollbar(ventana, orient="vertical", command=canvas.yview)

    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # Frame interno (AQUÍ va TODO el contenido)
    frame_contenido = ctk.CTkFrame(canvas, fg_color="#000000")
    canvas_window = canvas.create_window(
        (0, 0),
        window=frame_contenido,
        anchor="nw"
    )



    # Ajustar scroll automáticamente
    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig(canvas_window, width=canvas.winfo_width())

    frame_contenido.bind("<Configure>", on_frame_configure)

    # Scroll con rueda del mouse
    def on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", on_mousewheel)

    # =========================
    # Título
    # =========================
    titulo = ctk.CTkLabel(
        frame_contenido,
        text="PIPELINES",
        font=("Arial", 18, "bold"),
        fg_color="#000000"
    )
    titulo.pack(pady=10)

        # =========================
    # CONTENIDO PIPELINES
    # =========================
    for pipeline_id, data in PIPELINES_DATA.items():
        # Título del pipeline
        lbl = ctk.CTkLabel(
            frame_contenido,
            text=data["nombre"],
            font=("Arial", 13, "bold"),
            fg_color="#000000"
        )
        lbl.pack(pady=(10, 3))

        frame_btns = ctk.CTkFrame(
            frame_contenido,
            fg_color="#000000"
        )
        frame_btns.pack(pady=2)

        # Botones con nombres MANUALES (animales)
        for boton in data["botones"]:
            btn = ctk.CTkButton(
                frame_btns,
                text=boton["texto"],
                command=lambda url=boton["url"]: abrir_url(url),
                height=BUTTON_HEIGHT,                 # ✅ misma altura
                corner_radius=PIPELINE_BUTTON_RADIUS,
                font=PIPELINE_BUTTON_FONT,            # ✅ misma fuente
                width=PIPELINE_BUTTON_WIDTH            # ✅ mismo ancho visual
            )
            btn.pack(side=tk.LEFT, padx=5)

            # Hover igual que los otros botones
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)


#Frame para SCRIPTS y PIPELINES (juntos y centrados)
frame_scripts_pipelines = ctk.CTkFrame(
    frame_kubectl,
    fg_color="#000000"
)
frame_scripts_pipelines.grid(row=2, column=0, pady=1)



btn_script = ctk.CTkButton(
    frame_scripts_pipelines,   # ✅ cambia el padre
    text="SCRIPTS",
    command=mostrar_script,
    height=BUTTON_HEIGHT,
    corner_radius=10,
    width=8,
    font=("Arial", 11, "bold")
)
btn_script.pack(side=tk.LEFT, padx=5)
btn_script.bind("<Enter>", on_enter)
btn_script.bind("<Leave>", on_leave)


btn_pipelines = ctk.CTkButton(
    frame_scripts_pipelines,
    text="PIPELINES",
    command=mostrar_pipelines,
    height=BUTTON_HEIGHT,
    corner_radius=10,
    width=8,
    font=("Arial", 11, "bold")
)
btn_pipelines.pack(side=tk.LEFT, padx=5)
btn_pipelines.bind("<Enter>", on_enter)
btn_pipelines.bind("<Leave>", on_leave)





# Frame para el título y los botones de CONTACTOS
# Frame para el título y los botones de CONTACTOS
frame_contactos = ctk.CTkFrame(root, fg_color="#000000")
frame_contactos.pack(pady=0, fill="x")
frame_contactos.columnconfigure(0, weight=1)
frame_contactos.columnconfigure(1, weight=1)

label_contactos = ctk.CTkLabel(frame_contactos, text="CONTACTOS / GAME", font=("Arial", 12, "bold"), fg_color="#000000")
label_contactos.grid(row=0, column=0, columnspan=2,   pady=(3, 0), sticky="ew")



# Sub-frame centrado para los botones TEL y NUESTROS
subframe_botones_contactos = ctk.CTkFrame(frame_contactos, fg_color="#000000")
subframe_botones_contactos.grid(row=1, column=0, columnspan=2,   pady=(3, 0))

btn_tel = ctk.CTkButton(subframe_botones_contactos, text="VARIOS", command=mostrar_telefonos,
                    width=8, font=("Arial", 11, "bold"),
 height=BUTTON_HEIGHT, corner_radius=10 )
btn_tel.pack(side=tk.LEFT, padx=5)
btn_tel.bind("<Enter>", on_enter)
btn_tel.bind("<Leave>", on_leave)


#pregunticas


preguntas_cloud_practitioner = [

{
    "nivel": "Facil",
    "categoria": "Storage",
    "pregunta": "¿Qué servicio AWS proporciona almacenamiento de objetos?",
    "opciones": [
        "Amazon EC2",
        "Amazon EFS",
        "Amazon S3",
        "Amazon RDS"
    ],
    "correcta": 2,
    "explicacion": (
        "✅ Respuesta correcta: Amazon S3\n\n"

        "📖 ¿Qué es Amazon S3?\n"
        "Amazon Simple Storage Service (S3) es el servicio de almacenamiento "
        "de objetos de AWS. Permite almacenar cantidades prácticamente "
        "ilimitadas de información con una durabilidad extremadamente alta.\n\n"

        "📖 Conceptos importantes:\n"
        "- Bucket: contenedor donde se almacenan los archivos.\n"
        "- Objeto: archivo almacenado dentro del bucket.\n"
        "- Durabilidad: 99.999999999% (11 nueves).\n"
        "- Escalabilidad: puede crecer prácticamente sin límite.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación web puede almacenar fotografías de usuarios, "
        "videos, documentos PDF, respaldos (backups) y logs en S3.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Amazon EC2 es un servicio de cómputo.\n"
        "- Amazon EFS es almacenamiento compartido basado en archivos.\n"
        "- Amazon RDS es una base de datos relacional.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si ves palabras como bucket, archivo, imagen, backup, "
        "almacenamiento masivo o almacenamiento de objetos, "
        "la respuesta casi siempre será Amazon S3."
    )
},

{
    "nivel": "Facil",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio permite ejecutar máquinas virtuales?",
    "opciones": [
        "Amazon EC2",
        "Amazon S3",
        "Amazon Route 53",
        "Amazon SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EC2\n\n"

        "📖 ¿Qué es Amazon EC2?\n"
        "EC2 significa Elastic Compute Cloud. Es el servicio que permite "
        "crear y administrar servidores virtuales dentro de AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Instancia EC2: servidor virtual.\n"
        "- AMI: plantilla utilizada para crear instancias.\n"
        "- Tipo de instancia: define CPU y memoria.\n"
        "- EBS: almacenamiento normalmente asociado a EC2.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede instalar Apache, Nginx, IIS, SQL Server o "
        "cualquier aplicación corporativa dentro de una instancia EC2.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- S3 almacena objetos y archivos.\n"
        "- Route 53 administra DNS.\n"
        "- SNS envía mensajes y notificaciones.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de CPU, RAM, servidores, Windows, Linux "
        "o sistemas operativos administrados por el cliente, "
        "normalmente la respuesta es EC2."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio proporciona DNS administrado?",
    "opciones": [
        "CloudWatch",
        "ECS",
        "Route 53",
        "IAM"
    ],
    "correcta": 2,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Route 53\n\n"

        "📖 ¿Qué es Route 53?\n"
        "Route 53 es el servicio DNS administrado de AWS.\n\n"

        "📖 ¿Qué es DNS?\n"
        "DNS significa Domain Name System. Su función es traducir "
        "nombres fáciles de recordar como www.empresa.com en "
        "direcciones IP que utilizan los servidores.\n\n"

        "💡 Ejemplo real:\n"
        "Cuando un usuario escribe amazon.com en el navegador, "
        "un servicio DNS ayuda a localizar el servidor correcto.\n\n"

        "📖 Funciones de Route 53:\n"
        "- Administración de dominios.\n"
        "- Resolución de nombres.\n"
        "- Enrutamiento basado en ubicación.\n"
        "- Health Checks.\n\n"

        "❌ Opciones incorrectas:\n"
        "- CloudWatch monitorea recursos.\n"
        "- ECS ejecuta contenedores.\n"
        "- IAM administra usuarios y permisos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona DNS, dominios, hostname o "
        "resolución de nombres, piensa en Route 53."
    )
},

{
    "nivel": "Medio",
    "categoria": "Monitoring",
    "pregunta": "¿Qué servicio registra llamadas API realizadas en AWS?",
    "opciones": [
        "CloudTrail",
        "CloudWatch",
        "Route 53",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS CloudTrail\n\n"

        "📖 ¿Qué es CloudTrail?\n"
        "CloudTrail es el servicio de auditoría de AWS. Registra "
        "las acciones realizadas dentro de una cuenta AWS.\n\n"

        "📖 Información que registra:\n"
        "- Usuario que ejecutó la acción.\n"
        "- Hora exacta.\n"
        "- Dirección IP origen.\n"
        "- Servicio afectado.\n"
        "- Operación realizada.\n\n"

        "💡 Ejemplo real:\n"
        "Si alguien elimina una instancia EC2 en producción, "
        "CloudTrail permite saber quién realizó la operación.\n\n"

        "📖 Diferencia entre CloudTrail y CloudWatch:\n"
        "- CloudTrail = Auditoría y eventos.\n"
        "- CloudWatch = Monitoreo y métricas.\n\n"

        "❌ Opciones incorrectas:\n"
        "- CloudWatch monitorea recursos.\n"
        "- Route 53 administra DNS.\n"
        "- Athena ejecuta consultas SQL.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta incluye frases como "
        "'¿Quién realizó esta acción?' o "
        "'¿Quién eliminó este recurso?', "
        "la respuesta suele ser CloudTrail."
    )
},

{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Cuál es el servicio CDN de AWS?",
    "opciones": [
        "CloudFront",
        "S3",
        "ELB",
        "Route 53"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon CloudFront\n\n"

        "📖 ¿Qué es CloudFront?\n"
        "CloudFront es la red de distribución de contenido (CDN) "
        "de AWS.\n\n"

        "📖 ¿Qué es un CDN?\n"
        "Un Content Delivery Network distribuye copias del contenido "
        "en múltiples ubicaciones del mundo para entregar la información "
        "más rápido a los usuarios.\n\n"

        "💡 Ejemplo real:\n"
        "Un usuario en Colombia puede descargar imágenes, videos o "
        "archivos desde una ubicación cercana en lugar de hacerlo "
        "desde una región distante de AWS.\n\n"

        "📖 Beneficios:\n"
        "- Menor latencia.\n"
        "- Mayor velocidad de carga.\n"
        "- Menor carga en servidores origen.\n"
        "- Mejor experiencia de usuario.\n\n"

        "❌ Opciones incorrectas:\n"
        "- S3 almacena contenido.\n"
        "- ELB distribuye tráfico entre servidores.\n"
        "- Route 53 administra DNS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona distribución global, "
        "caché, baja latencia o contenido estático, "
        "la respuesta suele ser CloudFront."
    )
},

{
    "nivel": "Medio",
    "categoria": "Containers",
    "pregunta": "¿Qué servicio AWS permite ejecutar contenedores Docker?",
    "opciones": [
        "ECS",
        "IAM",
        "Route 53",
        "S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon ECS\n\n"

        "📖 ¿Qué es Amazon ECS?\n"
        "Amazon Elastic Container Service (ECS) es un servicio que "
        "permite ejecutar, administrar y escalar contenedores Docker "
        "de forma sencilla dentro de AWS.\n\n"

        "📖 ¿Qué es un contenedor?\n"
        "Un contenedor es un paquete ligero que incluye una aplicación, "
        "sus bibliotecas y configuraciones necesarias para ejecutarse "
        "de forma consistente en diferentes entornos.\n\n"

        "📖 Conceptos importantes:\n"
        "- ECS: Orquestador de contenedores de AWS.\n"
        "- Docker: Tecnología utilizada para crear contenedores.\n"
        "- Fargate: Permite ejecutar contenedores sin administrar servidores.\n"
        "- Cluster: Grupo de recursos donde se ejecutan los contenedores.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede empaquetar una API en Docker y desplegar "
        "múltiples copias utilizando ECS para soportar miles de usuarios.\n\n"

        "❌ Opciones incorrectas:\n"
        "- IAM gestiona usuarios y permisos.\n"
        "- Route 53 administra DNS.\n"
        "- S3 almacena archivos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si ves Docker o contenedores, normalmente las respuestas "
        "correctas serán ECS, EKS o Fargate."
    )
},

{
    "nivel": "Medio",
    "categoria": "Database",
    "pregunta": "¿Qué servicio permite consultar datos en S3 usando SQL?",
    "opciones": [
        "Athena",
        "CloudTrail",
        "IAM",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Athena\n\n"

        "📖 ¿Qué es Athena?\n"
        "Amazon Athena es un servicio serverless que permite consultar "
        "datos almacenados en Amazon S3 utilizando sentencias SQL.\n\n"

        "📖 ¿Qué significa Serverless?\n"
        "El usuario no administra servidores. AWS se encarga de la "
        "infraestructura y únicamente se paga por las consultas ejecutadas.\n\n"

        "📖 Ventajas:\n"
        "- No requiere servidores.\n"
        "- Consultas SQL estándar.\n"
        "- Integración nativa con S3.\n"
        "- Pago por uso.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa almacena logs en S3 y utiliza Athena para "
        "analizar cuántos usuarios ingresaron a una aplicación "
        "durante el último mes.\n\n"

        "❌ Opciones incorrectas:\n"
        "- CloudTrail audita acciones.\n"
        "- IAM administra permisos.\n"
        "- EFS es almacenamiento de archivos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si AWS menciona SQL sobre archivos almacenados en S3, "
        "la respuesta suele ser Athena."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué servicio permite crear infraestructura como código?",
    "opciones": [
        "CloudFormation",
        "CloudTrail",
        "CloudWatch",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS CloudFormation\n\n"

        "📖 ¿Qué es CloudFormation?\n"
        "CloudFormation permite crear y administrar recursos AWS "
        "mediante archivos de texto llamados plantillas.\n\n"

        "📖 ¿Qué es Infraestructura como Código (IaC)?\n"
        "Es una práctica que permite definir servidores, redes, "
        "bases de datos y otros recursos mediante código en lugar "
        "de configurarlos manualmente.\n\n"

        "📖 Ventajas:\n"
        "- Automatización.\n"
        "- Repetibilidad.\n"
        "- Menos errores humanos.\n"
        "- Control de versiones.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede desplegar una aplicación completa con "
        "EC2, VPC, RDS y Load Balancer usando una sola plantilla.\n\n"

        "❌ Opciones incorrectas:\n"
        "- CloudTrail registra eventos.\n"
        "- CloudWatch monitorea recursos.\n"
        "- SNS envía mensajes.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si lees Automatización de Infraestructura o "
        "Infrastructure as Code, piensa en CloudFormation."
    )
},

{
    "nivel": "Medio",
    "categoria": "Management",
    "pregunta": "¿Qué servicio administra múltiples cuentas AWS de forma centralizada?",
    "opciones": [
        "AWS Organizations",
        "S3",
        "IAM",
        "CloudWatch"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Organizations\n\n"

        "📖 ¿Qué es AWS Organizations?\n"
        "Es un servicio que permite administrar múltiples cuentas AWS "
        "desde una organización centralizada.\n\n"

        "📖 Características principales:\n"
        "- Administración centralizada.\n"
        "- Políticas de control de servicios (SCP).\n"
        "- Facturación consolidada.\n"
        "- Agrupación de cuentas por departamentos.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede tener cuentas separadas para Producción, "
        "Desarrollo, Pruebas y Seguridad, administrándolas desde "
        "una sola organización.\n\n"

        "📖 Diferencia con IAM:\n"
        "IAM administra usuarios dentro de una cuenta.\n"
        "Organizations administra múltiples cuentas AWS.\n\n"

        "❌ Opciones incorrectas:\n"
        "- S3 almacena datos.\n"
        "- IAM administra identidades.\n"
        "- CloudWatch monitorea recursos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando AWS mencione varias cuentas, gobierno, "
        "facturación consolidada o administración centralizada, "
        "la respuesta suele ser Organizations."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué servicio ayuda a controlar presupuestos y gastos?",
    "opciones": [
        "AWS Budgets",
        "Route 53",
        "ECS",
        "CloudFront"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Budgets\n\n"

        "📖 ¿Qué es AWS Budgets?\n"
        "AWS Budgets permite definir presupuestos personalizados "
        "y recibir alertas cuando se alcanza un determinado nivel "
        "de gasto o consumo.\n\n"

        "📖 ¿Qué puede monitorear?\n"
        "- Costos mensuales.\n"
        "- Costos diarios.\n"
        "- Uso de servicios.\n"
        "- Cobertura de Savings Plans.\n\n"

        "💡 Ejemplo real:\n"
        "Si una empresa tiene un presupuesto mensual de "
        "100 USD, AWS Budgets puede enviar notificaciones "
        "cuando se alcance el 80%, 90% o 100% del presupuesto.\n\n"

        "📖 Beneficio principal:\n"
        "Ayuda a evitar sorpresas en la factura de AWS.\n\n"

        "❌ Opciones incorrectas:\n"
        "- Route 53 administra DNS.\n"
        "- ECS ejecuta contenedores.\n"
        "- CloudFront distribuye contenido.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de presupuestos, alertas de gastos "
        "o control financiero, normalmente la respuesta será AWS Budgets."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio permite administrar claves de cifrado utilizadas por AWS?",
    "opciones": [
        "KMS",
        "IAM",
        "CloudWatch",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS KMS\n\n"

        "📖 ¿Qué es AWS KMS?\n"
        "AWS Key Management Service (KMS) es el servicio utilizado para "
        "crear, almacenar y administrar claves criptográficas.\n\n"

        "📖 ¿Qué es el cifrado?\n"
        "El cifrado transforma información legible en información "
        "ilegible para protegerla frente a accesos no autorizados.\n\n"

        "📖 ¿Dónde se utiliza KMS?\n"
        "- Amazon S3\n"
        "- Amazon EBS\n"
        "- Amazon RDS\n"
        "- AWS Secrets Manager\n"
        "- Más de 100 servicios AWS\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa almacena información financiera en S3 y utiliza "
        "KMS para administrar las claves que protegen esos datos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona claves de cifrado o "
        "encryption keys, normalmente la respuesta será KMS."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Billing",
    "pregunta": "¿Qué plan de soporte incluye un Technical Account Manager dedicado?",
    "opciones": [
        "Enterprise",
        "Business",
        "Developer",
        "Basic"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Enterprise Support\n\n"

        "📖 ¿Qué es un Technical Account Manager (TAM)?\n"
        "Es un especialista de AWS que ayuda a diseñar, optimizar y "
        "operar cargas de trabajo empresariales.\n\n"

        "📖 Características del soporte Enterprise:\n"
        "- TAM dedicado.\n"
        "- Arquitectura y mejores prácticas.\n"
        "- Revisiones operativas.\n"
        "- Soporte para eventos críticos.\n"
        "- Tiempo de respuesta más rápido.\n\n"

        "💡 Ejemplo real:\n"
        "Un banco que utiliza AWS para aplicaciones críticas puede "
        "trabajar directamente con un TAM para reducir riesgos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si lees Technical Account Manager, la respuesta correcta "
        "es siempre Enterprise Support."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Architecture",
    "pregunta": "¿Qué servicio permite revisar arquitecturas según los pilares Well-Architected?",
    "opciones": [
        "Well-Architected Tool",
        "CloudFormation",
        "Athena",
        "Trusted Advisor"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Well-Architected Tool\n\n"

        "📖 ¿Qué es el Well-Architected Framework?\n"
        "Es un conjunto de mejores prácticas utilizado para diseñar "
        "arquitecturas seguras, eficientes y confiables en AWS.\n\n"

        "📖 Pilares principales:\n"
        "- Excelencia Operacional\n"
        "- Seguridad\n"
        "- Confiabilidad\n"
        "- Eficiencia de Rendimiento\n"
        "- Optimización de Costos\n"
        "- Sostenibilidad\n\n"

        "💡 Ejemplo real:\n"
        "Antes de poner una aplicación en producción, un arquitecto "
        "puede utilizar Well-Architected Tool para identificar riesgos "
        "y oportunidades de mejora.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona los pilares Well-Architected, "
        "la respuesta es Well-Architected Tool."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio permite administrar usuarios, grupos y permisos dentro de una cuenta AWS?",
    "opciones": [
        "IAM",
        "KMS",
        "CloudTrail",
        "Budgets"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS IAM\n\n"

        "📖 ¿Qué es IAM?\n"
        "Identity and Access Management (IAM) es el servicio que controla "
        "quién puede acceder a los recursos AWS y qué acciones puede realizar.\n\n"

        "📖 Conceptos importantes:\n"
        "- Usuarios\n"
        "- Grupos\n"
        "- Roles\n"
        "- Políticas\n\n"

        "💡 Ejemplo real:\n"
        "Un desarrollador puede tener permisos para crear instancias EC2 "
        "pero no para eliminar bases de datos de producción.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona permisos, acceso o autenticación, "
        "normalmente la respuesta es IAM."
    )
},

{
    "nivel": "Medio",
    "categoria": "Database",
    "pregunta": "¿Qué servicio AWS proporciona una base de datos relacional administrada?",
    "opciones": [
        "Amazon RDS",
        "Amazon S3",
        "Amazon ECS",
        "Amazon CloudFront"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon RDS\n\n"

        "📖 ¿Qué es Amazon RDS?\n"
        "Amazon Relational Database Service es un servicio administrado "
        "para bases de datos relacionales.\n\n"

        "📖 Motores soportados:\n"
        "- MySQL\n"
        "- PostgreSQL\n"
        "- MariaDB\n"
        "- SQL Server\n"
        "- Oracle\n\n"

        "📖 Beneficios:\n"
        "- Backups automáticos.\n"
        "- Alta disponibilidad.\n"
        "- Aplicación de parches.\n"
        "- Monitoreo integrado.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación de ventas puede almacenar clientes, productos "
        "y órdenes dentro de una base de datos RDS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona bases de datos relacionales administradas, "
        "la respuesta suele ser Amazon RDS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio permite ejecutar código sin administrar servidores?",
    "opciones": [
        "AWS Lambda",
        "Amazon EC2",
        "Amazon ECS",
        "Amazon EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Lambda\n\n"

        "📖 ¿Qué es AWS Lambda?\n"
        "AWS Lambda es un servicio serverless que permite ejecutar "
        "código sin necesidad de aprovisionar o administrar servidores.\n\n"

        "📖 ¿Qué significa Serverless?\n"
        "No significa que no existan servidores. Significa que AWS se "
        "encarga completamente de administrarlos por ti.\n\n"

        "📖 Ventajas:\n"
        "- No administrar infraestructura.\n"
        "- Escalado automático.\n"
        "- Pago únicamente por ejecución.\n"
        "- Integración con múltiples servicios AWS.\n\n"

        "💡 Ejemplo real:\n"
        "Cada vez que un usuario carga una imagen en S3, una función "
        "Lambda puede reducir automáticamente el tamaño de la imagen.\n\n"

        "❌ Opciones incorrectas:\n"
        "- EC2 requiere administrar servidores.\n"
        "- ECS administra contenedores.\n"
        "- EBS proporciona almacenamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta dice 'sin administrar servidores', "
        "'ejecución por eventos' o 'serverless', piensa en Lambda."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Cuál es una mejor práctica recomendada para la cuenta raíz de AWS?",
    "opciones": [
        "Activar MFA",
        "Compartir la contraseña con el equipo",
        "Usarla diariamente",
        "Crear todas las aplicaciones con ella"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Activar MFA\n\n"

        "📖 ¿Qué es la cuenta raíz?\n"
        "La cuenta raíz es la cuenta con mayores privilegios dentro "
        "de una cuenta AWS. Tiene acceso total a todos los recursos.\n\n"

        "📖 ¿Qué es MFA?\n"
        "Multi-Factor Authentication agrega una capa adicional de "
        "seguridad solicitando un segundo factor de autenticación.\n\n"

        "📖 Recomendaciones de AWS:\n"
        "- Activar MFA.\n"
        "- No utilizar la cuenta raíz diariamente.\n"
        "- Crear usuarios IAM para el trabajo cotidiano.\n"
        "- Proteger cuidadosamente las credenciales.\n\n"

        "💡 Ejemplo real:\n"
        "Aunque un atacante robe la contraseña de la cuenta raíz, "
        "seguiría necesitando el segundo factor para acceder.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando aparezca cuenta Root + Seguridad, "
        "MFA suele ser parte de la respuesta correcta."
    )
},

{
    "nivel": "Medio",
    "categoria": "Database",
    "pregunta": "¿Qué servicio AWS proporciona una base de datos NoSQL totalmente administrada?",
    "opciones": [
        "Amazon DynamoDB",
        "Amazon RDS",
        "Amazon EC2",
        "Amazon Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon DynamoDB\n\n"

        "📖 ¿Qué es DynamoDB?\n"
        "DynamoDB es una base de datos NoSQL completamente administrada "
        "por AWS, diseñada para ofrecer baja latencia y alto rendimiento.\n\n"

        "📖 ¿Qué es NoSQL?\n"
        "Las bases de datos NoSQL no utilizan tablas relacionales "
        "tradicionales como MySQL o SQL Server.\n\n"

        "📖 Características:\n"
        "- Escalabilidad automática.\n"
        "- Baja latencia.\n"
        "- Alta disponibilidad.\n"
        "- Administración completamente gestionada.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación móvil con millones de usuarios puede almacenar "
        "perfiles y sesiones en DynamoDB.\n\n"

        "❌ Opciones incorrectas:\n"
        "- RDS es relacional.\n"
        "- EC2 es cómputo.\n"
        "- Athena ejecuta consultas SQL.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si aparece la palabra NoSQL, la respuesta más frecuente "
        "será DynamoDB."
    )
},

{
    "nivel": "Medio",
    "categoria": "Monitoring",
    "pregunta": "¿Qué servicio permite monitorear métricas, logs y alarmas?",
    "opciones": [
        "CloudWatch",
        "CloudTrail",
        "Route 53",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon CloudWatch\n\n"

        "📖 ¿Qué es CloudWatch?\n"
        "CloudWatch es el servicio principal de monitoreo de AWS.\n\n"

        "📖 ¿Qué puede monitorear?\n"
        "- Uso de CPU.\n"
        "- Memoria.\n"
        "- Tráfico de red.\n"
        "- Logs.\n"
        "- Alarmas.\n\n"

        "💡 Ejemplo real:\n"
        "Una alarma puede enviar una notificación cuando una instancia "
        "EC2 supera el 80% de utilización de CPU.\n\n"

        "📖 Diferencia importante:\n"
        "- CloudWatch = Monitoreo.\n"
        "- CloudTrail = Auditoría.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando veas métricas, dashboards o alarmas, "
        "la respuesta normalmente es CloudWatch."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué servicio proporciona almacenamiento compartido para múltiples instancias EC2?",
    "opciones": [
        "Amazon EFS",
        "Amazon EBS",
        "Amazon S3",
        "Amazon Glacier"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EFS\n\n"

        "📖 ¿Qué es Amazon EFS?\n"
        "Elastic File System es un sistema de archivos compartido "
        "y administrado para Linux en AWS.\n\n"

        "📖 Características:\n"
        "- Almacenamiento compartido.\n"
        "- Escalado automático.\n"
        "- Acceso simultáneo desde varias instancias.\n"
        "- Compatible con NFS.\n\n"

        "💡 Ejemplo real:\n"
        "Varias instancias EC2 de una aplicación web pueden acceder "
        "al mismo conjunto de archivos almacenados en EFS.\n\n"

        "❌ Opciones incorrectas:\n"
        "- EBS normalmente se conecta a una instancia a la vez.\n"
        "- S3 es almacenamiento de objetos.\n"
        "- Glacier se utiliza para archivado.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona almacenamiento compartido "
        "entre múltiples instancias EC2, piensa en EFS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio distribuye tráfico entre múltiples servidores?",
    "opciones": [
        "Elastic Load Balancer",
        "Amazon S3",
        "Amazon Athena",
        "AWS Budgets"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Elastic Load Balancer (ELB)\n\n"

        "📖 ¿Qué es ELB?\n"
        "Elastic Load Balancer distribuye automáticamente tráfico "
        "entrante entre múltiples recursos AWS.\n\n"

        "📖 Beneficios:\n"
        "- Alta disponibilidad.\n"
        "- Tolerancia a fallos.\n"
        "- Escalabilidad.\n"
        "- Distribución automática de carga.\n\n"

        "💡 Ejemplo real:\n"
        "Si una tienda virtual recibe miles de visitantes, ELB "
        "puede distribuir las solicitudes entre varias instancias EC2.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona balanceo de carga o distribución "
        "de tráfico, la respuesta suele ser ELB."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio ajusta automáticamente la cantidad de instancias EC2 según la demanda?",
    "opciones": [
        "Auto Scaling",
        "CloudTrail",
        "IAM",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Auto Scaling\n\n"

        "📖 ¿Qué es Auto Scaling?\n"
        "Permite aumentar o reducir automáticamente la cantidad "
        "de instancias EC2 según la carga del sistema.\n\n"

        "📖 Beneficios:\n"
        "- Optimización de costos.\n"
        "- Mayor disponibilidad.\n"
        "- Escalado automático.\n"
        "- Mejor experiencia del usuario.\n\n"

        "💡 Ejemplo real:\n"
        "Un portal de ventas puede pasar de 2 a 10 instancias EC2 "
        "durante eventos de alto tráfico como Black Friday.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Escalabilidad automática = Auto Scaling."
    )
},

{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio permite crear una red privada virtual dentro de AWS?",
    "opciones": [
        "VPC",
        "CloudFront",
        "S3",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon VPC\n\n"

        "📖 ¿Qué es una VPC?\n"
        "Virtual Private Cloud permite crear redes privadas y "
        "aisladas dentro de AWS.\n\n"

        "📖 Componentes principales:\n"
        "- Subnets.\n"
        "- Route Tables.\n"
        "- Internet Gateway.\n"
        "- Security Groups.\n"
        "- NACLs.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede tener servidores públicos en una subnet "
        "y bases de datos privadas en otra subnet aislada.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando aparezca red privada, subnet o aislamiento de red, "
        "la respuesta suele ser VPC."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio evalúa continuamente configuraciones AWS y verifica cumplimiento de reglas?",
    "opciones": [
        "AWS Config",
        "CloudFront",
        "Lambda",
        "EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Config\n\n"

        "📖 ¿Qué es AWS Config?\n"
        "AWS Config registra configuraciones de recursos y evalúa "
        "si cumplen políticas definidas por la organización.\n\n"

        "📖 ¿Qué puede detectar?\n"
        "- Recursos no conformes.\n"
        "- Cambios en configuraciones.\n"
        "- Desviaciones de cumplimiento.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede exigir que todos los buckets S3 tengan "
        "cifrado habilitado. Config detectará excepciones.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si AWS menciona compliance, auditoría de configuración "
        "o seguimiento de cambios, piensa en AWS Config."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio ayuda a identificar vulnerabilidades en instancias EC2 y contenedores?",
    "opciones": [
        "Amazon Inspector",
        "GuardDuty",
        "Macie",
        "Shield"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Inspector\n\n"

        "📖 ¿Qué es Amazon Inspector?\n"
        "Es un servicio que analiza recursos AWS para identificar "
        "vulnerabilidades y problemas de seguridad.\n\n"

        "📖 Qué analiza:\n"
        "- Instancias EC2.\n"
        "- Imágenes de contenedores.\n"
        "- Vulnerabilidades de software.\n"
        "- Exposiciones de seguridad.\n\n"

        "💡 Ejemplo real:\n"
        "Inspector puede detectar que una instancia EC2 tiene "
        "software desactualizado con vulnerabilidades conocidas.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Vulnerabilidades = Inspector.\n"
        "Amenazas = GuardDuty.\n"
        "Datos sensibles = Macie."
    )
},

{
    "nivel": "Facil",
    "categoria": "Messaging",
    "pregunta": "¿Qué servicio AWS permite enviar notificaciones a múltiples destinatarios al mismo tiempo?",
    "opciones": [
        "Amazon SNS",
        "Amazon SQS",
        "Amazon EC2",
        "Amazon Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon SNS\n\n"

        "📖 ¿Qué es Amazon SNS?\n"
        "Amazon Simple Notification Service (SNS) es un servicio "
        "de mensajería que permite enviar notificaciones a múltiples "
        "suscriptores simultáneamente.\n\n"

        "📖 ¿Qué tipos de suscriptores soporta?\n"
        "- Correo electrónico.\n"
        "- SMS.\n"
        "- Funciones Lambda.\n"
        "- Aplicaciones móviles.\n"
        "- Otros servicios AWS.\n\n"

        "💡 Ejemplo real:\n"
        "Cuando una aplicación genera una alerta crítica, SNS puede "
        "notificar simultáneamente a administradores, desarrolladores "
        "y sistemas automatizados.\n\n"

        "🎯 Tip de examen AWS:\n"
        "SNS = Publicar un mensaje para muchos receptores."
    )
},

{
    "nivel": "Facil",
    "categoria": "Messaging",
    "pregunta": "¿Qué servicio AWS permite desacoplar aplicaciones mediante colas de mensajes?",
    "opciones": [
        "Amazon SQS",
        "Amazon SNS",
        "CloudFront",
        "Route 53"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon SQS\n\n"

        "📖 ¿Qué es Amazon SQS?\n"
        "Simple Queue Service (SQS) es un servicio de colas que permite "
        "desacoplar componentes de aplicaciones distribuidas.\n\n"

        "📖 ¿Qué significa desacoplar?\n"
        "Permite que una aplicación envíe mensajes sin depender "
        "directamente de que el sistema receptor esté disponible.\n\n"

        "💡 Ejemplo real:\n"
        "Una tienda online puede colocar pedidos en una cola SQS "
        "para que otros sistemas los procesen gradualmente.\n\n"

        "📖 Diferencia con SNS:\n"
        "- SNS envía mensajes inmediatamente a múltiples receptores.\n"
        "- SQS almacena mensajes en una cola para procesamiento posterior.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Colas de mensajes = SQS."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué servicio AWS está diseñado para almacenamiento de archivos a largo plazo con bajo costo?",
    "opciones": [
        "Amazon S3 Glacier",
        "Amazon EBS",
        "Amazon EFS",
        "Amazon EC2"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon S3 Glacier\n\n"

        "📖 ¿Qué es Glacier?\n"
        "Amazon S3 Glacier es un servicio de almacenamiento diseñado "
        "para archivado y conservación de datos a largo plazo.\n\n"

        "📖 Ventajas:\n"
        "- Bajo costo.\n"
        "- Alta durabilidad.\n"
        "- Ideal para información histórica.\n"
        "- Conservación durante años.\n\n"

        "💡 Ejemplo real:\n"
        "Una entidad financiera puede guardar registros históricos "
        "durante varios años utilizando Glacier para reducir costos.\n\n"

        "📖 Consideración importante:\n"
        "El acceso a los datos suele ser más lento que en S3 estándar.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Archivo histórico + costo mínimo = Glacier."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Cuál es el principal beneficio de implementar una base de datos RDS en modo Multi-AZ?",
    "opciones": [
        "Alta disponibilidad",
        "Menor costo",
        "Mayor espacio de almacenamiento",
        "Mayor velocidad de internet"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Alta disponibilidad\n\n"

        "📖 ¿Qué significa Multi-AZ?\n"
        "Significa que AWS mantiene una copia sincronizada de la "
        "base de datos en una zona de disponibilidad diferente.\n\n"

        "📖 Beneficio principal:\n"
        "Si una zona de disponibilidad falla, AWS puede realizar "
        "el failover automáticamente hacia la instancia de respaldo.\n\n"

        "💡 Ejemplo real:\n"
        "Si ocurre una falla de infraestructura en una zona, "
        "la aplicación puede continuar funcionando con mínima interrupción.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Multi-AZ casi siempre está relacionado con "
        "alta disponibilidad y recuperación ante fallos."
    )
},

{
    "nivel": "Facil",
    "categoria": "Architecture",
    "pregunta": "¿Qué es una Availability Zone en AWS?",
    "opciones": [
        "Un centro de datos independiente dentro de una región",
        "Una cuenta AWS",
        "Una VPC",
        "Un bucket S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Un centro de datos independiente dentro de una región\n\n"

        "📖 ¿Qué es una Availability Zone?\n"
        "Una Availability Zone (AZ) es una ubicación física aislada "
        "dentro de una región AWS.\n\n"

        "📖 ¿Qué es una región?\n"
        "Una región es una ubicación geográfica que contiene "
        "múltiples Availability Zones.\n\n"

        "💡 Ejemplo real:\n"
        "La región us-east-1 contiene varias zonas de disponibilidad "
        "independientes para aumentar la resiliencia.\n\n"

        "📖 Beneficios:\n"
        "- Alta disponibilidad.\n"
        "- Tolerancia a fallos.\n"
        "- Recuperación ante desastres.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Región = conjunto de AZ.\n"
        "AZ = centro de datos aislado."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio protege aplicaciones web contra ataques como SQL Injection y Cross-Site Scripting (XSS)?",
    "opciones": [
        "AWS WAF",
        "AWS Shield",
        "GuardDuty",
        "Macie"
    ],
    "correcta": 0,
    "explicacion": (
    "✅ Respuesta correcta: AWS WAF\n\n"
    "📖 ¿Qué es?\n"
    "AWS WAF (Web Application Firewall) es un servicio de seguridad que protege aplicaciones web contra ataques comunes a nivel HTTP y HTTPS.\n\n"
    "📖 Conceptos importantes\n"
    "- Filtra solicitudes web entrantes.\n"
    "- Protege contra SQL Injection (SQLi).\n"
    "- Protege contra Cross-Site Scripting (XSS).\n"
    "- Funciona con CloudFront, Application Load Balancer y API Gateway.\n"
    "- Permite crear reglas personalizadas.\n\n"
    "📖 Beneficios o características\n"
    "- Protección de aplicaciones web.\n"
    "- Reducción de tráfico malicioso.\n"
    "- Reglas administradas por AWS.\n"
    "- Integración sencilla con otros servicios.\n\n"
    "💡 Ejemplo real\n"
    "Una tienda online utiliza AWS WAF para bloquear automáticamente solicitudes maliciosas que intentan explotar vulnerabilidades del sitio web.\n\n"
    "❌ Por qué las demás son incorrectas\n"
    "- AWS Shield protege contra ataques DDoS.\n"
    "- GuardDuty detecta amenazas y comportamientos sospechosos.\n"
    "- Macie identifica información sensible en S3.\n\n"
    "🎯 Tip de examen AWS\n"
    "Ataques web, SQL Injection o XSS normalmente apuntan a AWS WAF."
)
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio almacena credenciales, contraseñas y secretos de forma segura?",
    "opciones": [
        "AWS Secrets Manager",
        "AWS Budgets",
        "Athena",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Secrets Manager\n\n"
        "📖 Permite almacenar y rotar automáticamente credenciales.\n\n"
        "💡 Ejemplo:\n"
        "Guardar la contraseña de una base de datos RDS sin incluirla en el código."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio protege aplicaciones web contra ataques como SQL Injection y Cross-Site Scripting (XSS)?",
    "opciones": [
        "AWS WAF",
        "AWS Shield",
        "GuardDuty",
        "Macie"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS WAF\n\n"
        "📖 ¿Qué es?\n"
        "AWS WAF (Web Application Firewall) es un servicio de seguridad que protege aplicaciones web y APIs contra ataques comunes dirigidos a la capa de aplicación.\n\n"
        "📖 Conceptos importantes\n"
        "- Filtra tráfico HTTP y HTTPS.\n"
        "- Bloquea SQL Injection (SQLi).\n"
        "- Bloquea Cross-Site Scripting (XSS).\n"
        "- Funciona con CloudFront, Application Load Balancer y API Gateway.\n"
        "- Permite crear reglas personalizadas.\n\n"
        "📖 Beneficios o características\n"
        "- Protección de aplicaciones web.\n"
        "- Mitigación de tráfico malicioso.\n"
        "- Reglas administradas por AWS.\n"
        "- Fácil integración con servicios AWS.\n\n"
        "💡 Ejemplo real\n"
        "Una tienda online bloquea intentos de SQL Injection antes de que lleguen a la base de datos.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- AWS Shield protege contra ataques DDoS.\n"
        "- GuardDuty detecta amenazas.\n"
        "- Macie identifica datos sensibles.\n\n"
        "🎯 Tip de examen AWS\n"
        "Ataques web, SQL Injection o XSS = AWS WAF."
    )
},
{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio almacena credenciales, contraseñas y secretos de forma segura?",
    "opciones": [
        "AWS Secrets Manager",
        "AWS Budgets",
        "Athena",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Secrets Manager\n\n"
        "📖 ¿Qué es?\n"
        "AWS Secrets Manager permite almacenar, administrar y rotar credenciales, contraseñas, claves API y otros secretos de forma segura.\n\n"
        "📖 Conceptos importantes\n"
        "- Integración con AWS KMS.\n"
        "- Rotación automática de credenciales.\n"
        "- Control de acceso mediante IAM.\n"
        "- Compatible con RDS y aplicaciones.\n\n"
        "📖 Beneficios o características\n"
        "- Mayor seguridad.\n"
        "- Menor exposición de credenciales.\n"
        "- Automatización.\n"
        "- Auditoría simplificada.\n\n"
        "💡 Ejemplo real\n"
        "Una aplicación obtiene la contraseña de una base de datos desde Secrets Manager sin almacenarla en el código.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Budgets controla costos.\n"
        "- Athena ejecuta consultas SQL.\n"
        "- CloudTrail registra actividades.\n\n"
        "🎯 Tip de examen AWS\n"
        "Secretos, credenciales, tokens o contraseñas = Secrets Manager."
    )
},
{
    "nivel": "Medio",
    "categoria": "Management",
    "pregunta": "¿Qué servicio proporciona recomendaciones de mejores prácticas en AWS?",
    "opciones": [
        "Trusted Advisor",
        "CloudTrail",
        "Route 53",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Trusted Advisor\n\n"
        "📖 ¿Qué es?\n"
        "Servicio que analiza recursos AWS y genera recomendaciones basadas en mejores prácticas.\n\n"
        "📖 Conceptos importantes\n"
        "- Optimización de costos.\n"
        "- Seguridad.\n"
        "- Rendimiento.\n"
        "- Tolerancia a fallos.\n"
        "- Límites de servicio.\n\n"
        "📖 Beneficios o características\n"
        "- Reducción de costos.\n"
        "- Mayor seguridad.\n"
        "- Mejor disponibilidad.\n"
        "- Optimización continua.\n\n"
        "💡 Ejemplo real\n"
        "Detecta instancias EC2 infrautilizadas y recomienda eliminarlas para ahorrar dinero.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail registra actividades.\n"
        "- Route 53 administra DNS.\n"
        "- Athena consulta datos.\n\n"
        "🎯 Tip de examen AWS\n"
        "Buenas prácticas automáticas = Trusted Advisor."
    )
},
{
    "nivel": "Medio",
    "categoria": "Management",
    "pregunta": "¿Qué servicio permite administrar servidores y recursos desde una consola centralizada?",
    "opciones": [
        "AWS Systems Manager",
        "IAM",
        "ECS",
        "CloudFront"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Systems Manager\n\n"
        "📖 ¿Qué es?\n"
        "Servicio utilizado para administrar servidores y recursos AWS desde una ubicación centralizada.\n\n"
        "📖 Conceptos importantes\n"
        "- Gestión de parches.\n"
        "- Inventario de recursos.\n"
        "- Automatización.\n"
        "- Session Manager.\n"
        "- Parameter Store.\n\n"
        "📖 Beneficios o características\n"
        "- Administración centralizada.\n"
        "- Menor trabajo manual.\n"
        "- Automatización operativa.\n"
        "- Mayor control del entorno.\n\n"
        "💡 Ejemplo real\n"
        "Actualizar cientos de instancias EC2 desde una única consola.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- IAM administra permisos.\n"
        "- ECS ejecuta contenedores.\n"
        "- CloudFront distribuye contenido.\n\n"
        "🎯 Tip de examen AWS\n"
        "Administración centralizada de servidores = Systems Manager."
    )
},
{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué opción ayuda a reducir costos comprometiéndose con uso a largo plazo?",
    "opciones": [
        "Savings Plans",
        "CloudTrail",
        "IAM",
        "Route 53"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Savings Plans\n\n"
        "📖 ¿Qué es?\n"
        "Savings Plans permite obtener descuentos a cambio de comprometer una cantidad determinada de uso durante 1 o 3 años.\n\n"
        "📖 Conceptos importantes\n"
        "- Compromiso de uso.\n"
        "- Duración de 1 o 3 años.\n"
        "- Menor costo que On-Demand.\n"
        "- Aplicación automática de descuentos.\n\n"
        "📖 Beneficios o características\n"
        "- Ahorro significativo.\n"
        "- Facturación predecible.\n"
        "- Flexibilidad.\n"
        "- Optimización de costos.\n\n"
        "💡 Ejemplo real\n"
        "Una empresa con consumo constante de EC2 obtiene descuentos comprometiendo uso por varios años.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail audita actividades.\n"
        "- IAM administra accesos.\n"
        "- Route 53 administra DNS.\n\n"
        "🎯 Tip de examen AWS\n"
        "Compromiso a largo plazo para ahorrar = Savings Plans."
    )
},
{
    "nivel": "Facil",
    "categoria": "Storage",
    "pregunta": "¿Qué servicio proporciona bloques de almacenamiento para instancias EC2?",
    "opciones": [
        "Amazon EBS",
        "Amazon S3",
        "Amazon Glacier",
        "Amazon SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EBS\n\n"
        "📖 ¿Qué es?\n"
        "Amazon Elastic Block Store (EBS) proporciona almacenamiento persistente de bloques para instancias EC2.\n\n"
        "📖 Conceptos importantes\n"
        "- Funciona como disco duro virtual.\n"
        "- Almacenamiento persistente.\n"
        "- Compatible con Snapshots.\n"
        "- Alto rendimiento.\n\n"
        "📖 Beneficios o características\n"
        "- Baja latencia.\n"
        "- Alta disponibilidad.\n"
        "- Respaldos mediante Snapshots.\n"
        "- Fácil escalabilidad.\n\n"
        "💡 Ejemplo real\n"
        "El sistema operativo de una instancia EC2 puede almacenarse en un volumen EBS.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- S3 es almacenamiento de objetos.\n"
        "- Glacier es archivado.\n"
        "- SNS es mensajería.\n\n"
        "🎯 Tip de examen AWS\n"
        "Disco duro de EC2 = EBS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Database",
    "pregunta": "¿Cuál es el servicio NoSQL administrado de AWS?",
    "opciones": [
        "DynamoDB",
        "RDS",
        "Athena",
        "Aurora"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: DynamoDB\n\n"
        "📖 Base de datos NoSQL de alto rendimiento y completamente administrada."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué servicio permite conectar una red local con AWS mediante una conexión dedicada?",
    "opciones": [
        "AWS Direct Connect",
        "CloudFront",
        "S3",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Direct Connect\n\n"
        "📖 Proporciona una conexión privada entre AWS y un centro de datos local."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué componente permite acceso a Internet desde una VPC?",
    "opciones": [
        "Internet Gateway",
        "NACL",
        "IAM",
        "EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Internet Gateway\n\n"
        "📖 Es el componente que conecta una VPC con Internet."
    )
},

{
    "nivel": "Medio",
    "categoria": "Containers",
    "pregunta": "¿Qué servicio proporciona Kubernetes administrado por AWS?",
    "opciones": [
        "Amazon EKS",
        "Amazon ECS",
        "Lambda",
        "RDS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EKS\n\n"
        "📖 Amazon Elastic Kubernetes Service administra clústeres Kubernetes."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué principio recomienda otorgar únicamente los permisos necesarios?",
    "opciones": [
        "Principio de mínimo privilegio",
        "Multi-AZ",
        "Auto Scaling",
        "Edge Location"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Principio de mínimo privilegio\n\n"
        "📖 Un usuario debe tener solamente los permisos requeridos para realizar su trabajo."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué característica de S3 permite recuperar versiones anteriores de un archivo?",
    "opciones": [
        "Versioning",
        "CloudFront",
        "EBS",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Versioning\n\n"
        "📖 Permite conservar versiones antiguas y recuperar archivos eliminados."
    )
},

{
    "nivel": "Medio",
    "categoria": "Analytics",
    "pregunta": "¿Qué servicio permite procesar grandes volúmenes de datos usando Hadoop y Spark?",
    "opciones": [
        "Amazon EMR",
        "Lambda",
        "SNS",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EMR\n\n"
        "📖 Elastic MapReduce facilita el procesamiento masivo de datos."
    )
},

{
    "nivel": "Facil",
    "categoria": "Billing",
    "pregunta": "¿Qué herramienta muestra el detalle de costos y consumo de AWS?",
    "opciones": [
        "Cost Explorer",
        "CloudWatch",
        "Route 53",
        "Inspector"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Cost Explorer\n\n"
        "📖 Permite visualizar y analizar gastos históricos de AWS."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Cuál es una ventaja principal de utilizar múltiples Availability Zones?",
    "opciones": [
        "Alta disponibilidad",
        "Menor costo",
        "Más almacenamiento",
        "Más usuarios IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Alta disponibilidad\n\n"
        "📖 Distribuir recursos entre varias AZ mejora la resiliencia ante fallos."
    )
},

{
    "nivel": "Facil",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio permite ejecutar funciones disparadas por eventos?",
    "opciones": [
        "AWS Lambda",
        "EBS",
        "S3",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Lambda\n\n"
        "📖 Servicio serverless ejecutado bajo demanda."
    )
},

{
    "nivel": "Medio",
    "categoria": "Database",
    "pregunta": "¿Qué base de datos relacional administrada es compatible con MySQL y PostgreSQL?",
    "opciones": [
        "Amazon Aurora",
        "DynamoDB",
        "Athena",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Aurora\n\n"
        "📖 Aurora es una base de datos relacional de alto rendimiento desarrollada por AWS."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio centraliza hallazgos de seguridad provenientes de múltiples servicios AWS?",
    "opciones": [
        "Security Hub",
        "CloudFront",
        "Athena",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Security Hub\n\n"
        "📖 ¿Qué es?\n"
        "AWS Security Hub proporciona una vista centralizada del estado de seguridad de una cuenta u organización AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Consolida hallazgos de seguridad.\n"
        "- Integra GuardDuty, Inspector y Macie.\n"
        "- Centraliza múltiples cuentas AWS.\n"
        "- Facilita auditorías y cumplimiento.\n\n"
        "📖 Beneficios o características\n"
        "- Visibilidad centralizada.\n"
        "- Menor complejidad operativa.\n"
        "- Priorización de hallazgos.\n"
        "- Mejor postura de seguridad.\n\n"
        "💡 Ejemplo real\n"
        "Un equipo de seguridad revisa alertas de varias cuentas AWS desde un único panel.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudFront es una CDN.\n"
        "- Athena consulta datos.\n"
        "- SNS envía notificaciones.\n\n"
        "🎯 Tip de examen AWS\n"
        "Panel unificado de seguridad = Security Hub."
    )
},
{
    "nivel": "Facil",
    "categoria": "Management",
    "pregunta": "¿Qué consola web permite administrar recursos AWS desde un navegador?",
    "opciones": [
        "AWS Management Console",
        "CloudTrail",
        "Lambda",
        "EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Management Console\n\n"
        "📖 ¿Qué es?\n"
        "AWS Management Console es la interfaz gráfica basada en navegador utilizada para administrar servicios y recursos AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Acceso mediante navegador web.\n"
        "- Administración visual.\n"
        "- Compatible con todos los servicios AWS.\n"
        "- Integración con IAM.\n\n"
        "📖 Beneficios o características\n"
        "- Fácil de utilizar.\n"
        "- No requiere línea de comandos.\n"
        "- Visualización centralizada.\n"
        "- Apropiada para administración diaria.\n\n"
        "💡 Ejemplo real\n"
        "Un administrador crea una instancia EC2 utilizando formularios gráficos desde la consola.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail audita acciones.\n"
        "- Lambda ejecuta código.\n"
        "- EBS proporciona almacenamiento.\n\n"
        "🎯 Tip de examen AWS\n"
        "Interfaz gráfica de AWS = AWS Management Console."
    )
},
{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué característica del cloud computing permite aumentar recursos según la demanda?",
    "opciones": [
        "Elasticidad",
        "Durabilidad",
        "Auditoría",
        "Archivado"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Elasticidad\n\n"
        "📖 ¿Qué es?\n"
        "La elasticidad es la capacidad de aumentar o disminuir recursos de forma dinámica según la demanda del negocio.\n\n"
        "📖 Conceptos importantes\n"
        "- Escalado automático.\n"
        "- Ajuste dinámico de recursos.\n"
        "- Optimización de costos.\n"
        "- Uso eficiente de capacidad.\n\n"
        "📖 Beneficios o características\n"
        "- Pago únicamente por lo necesario.\n"
        "- Mayor eficiencia.\n"
        "- Adaptación a cambios de carga.\n"
        "- Mejor experiencia para usuarios.\n\n"
        "💡 Ejemplo real\n"
        "Una tienda online aumenta servidores durante una campaña comercial y los reduce cuando termina.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Durabilidad se relaciona con protección de datos.\n"
        "- Auditoría registra acciones.\n"
        "- Archivado almacena información histórica.\n\n"
        "🎯 Tip de examen AWS\n"
        "Aumentar y reducir recursos automáticamente = Elasticidad."
    )
},
{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Cuál es la ventaja principal del modelo Pay-As-You-Go?",
    "opciones": [
        "Pagar únicamente por lo que se usa",
        "Comprar hardware",
        "Contratar licencias perpetuas",
        "Pagar capacidad máxima siempre"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Pagar únicamente por lo que se usa\n\n"
        "📖 ¿Qué es?\n"
        "Pay-As-You-Go es el modelo de consumo de AWS donde los clientes pagan solamente por los recursos efectivamente utilizados.\n\n"
        "📖 Conceptos importantes\n"
        "- Sin inversión inicial.\n"
        "- Sin contratos obligatorios.\n"
        "- Pago por consumo.\n"
        "- Costos variables.\n\n"
        "📖 Beneficios o características\n"
        "- Menor riesgo financiero.\n"
        "- Mayor flexibilidad.\n"
        "- Optimización de costos.\n"
        "- Escalabilidad económica.\n\n"
        "💡 Ejemplo real\n"
        "Una startup puede lanzar una aplicación sin comprar servidores físicos ni hardware.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- No requiere compra de hardware.\n"
        "- No obliga a licencias perpetuas.\n"
        "- No se paga capacidad máxima constantemente.\n\n"
        "🎯 Tip de examen AWS\n"
        "Modelo cloud clásico = Pay-As-You-Go."
    )
},
{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio genera certificados SSL/TLS administrados por AWS?",
    "opciones": [
        "AWS Certificate Manager",
        "AWS Shield",
        "KMS",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Certificate Manager (ACM)\n\n"
        "📖 ¿Qué es?\n"
        "ACM permite emitir, administrar y renovar certificados SSL/TLS utilizados para proteger aplicaciones y sitios web.\n\n"
        "📖 Conceptos importantes\n"
        "- Certificados SSL/TLS.\n"
        "- Renovación automática.\n"
        "- Integración con ELB.\n"
        "- Integración con CloudFront.\n\n"
        "📖 Beneficios o características\n"
        "- Mayor seguridad.\n"
        "- Menor administración manual.\n"
        "- Implementación sencilla.\n"
        "- Certificados administrados por AWS.\n\n"
        "💡 Ejemplo real\n"
        "Un sitio web HTTPS utiliza certificados emitidos y renovados automáticamente mediante ACM.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Shield protege contra DDoS.\n"
        "- KMS administra claves.\n"
        "- IAM administra identidades.\n\n"
        "🎯 Tip de examen AWS\n"
        "HTTPS, SSL o TLS = ACM."
    )
},
{
    "nivel": "Facil",
    "categoria": "Architecture",
    "pregunta": "¿Cuál es una ventaja clave de usar la nube de AWS frente a infraestructura tradicional?",
    "opciones": [
        "Escalabilidad bajo demanda",
        "Comprar servidores físicos",
        "Mayor tiempo de implementación",
        "Menor flexibilidad"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Escalabilidad bajo demanda\n\n"
        "📖 ¿Qué es?\n"
        "La escalabilidad bajo demanda permite aumentar o reducir recursos rápidamente según las necesidades del negocio.\n\n"
        "📖 Conceptos importantes\n"
        "- Aprovisionamiento rápido.\n"
        "- Elasticidad.\n"
        "- Pago por uso.\n"
        "- Automatización.\n\n"
        "📖 Beneficios o características\n"
        "- Menor inversión inicial.\n"
        "- Mayor agilidad.\n"
        "- Respuesta rápida al crecimiento.\n"
        "- Optimización de costos.\n\n"
        "💡 Ejemplo real\n"
        "Una aplicación puede aumentar servidores en minutos durante un pico de tráfico.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- AWS evita comprar hardware físico.\n"
        "- Reduce tiempos de implementación.\n"
        "- Incrementa la flexibilidad.\n\n"
        "🎯 Tip de examen AWS\n"
        "Uno de los beneficios más importantes de la nube = Escalabilidad bajo demanda."
    )
},
{
    "nivel": "Medio",
    "categoria": "Management",
    "pregunta": "¿Qué servicio permite automatizar flujos de trabajo entre servicios AWS?",
    "opciones": [
        "AWS Step Functions",
        "Route 53",
        "EBS",
        "Macie"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Step Functions\n\n"
        "📖 ¿Qué es?\n"
        "AWS Step Functions permite coordinar y orquestar múltiples servicios AWS mediante flujos de trabajo visuales.\n\n"
        "📖 Conceptos importantes\n"
        "- Workflows visuales.\n"
        "- Integración con Lambda.\n"
        "- Automatización de procesos.\n"
        "- Control de estados.\n\n"
        "📖 Beneficios o características\n"
        "- Menor complejidad.\n"
        "- Automatización.\n"
        "- Mayor confiabilidad.\n"
        "- Seguimiento de ejecución.\n\n"
        "💡 Ejemplo real\n"
        "Un proceso puede validar datos, ejecutar Lambda y almacenar resultados de manera secuencial.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Route 53 administra DNS.\n"
        "- EBS es almacenamiento.\n"
        "- Macie analiza datos sensibles.\n\n"
        "🎯 Tip de examen AWS\n"
        "Orquestación y workflows = Step Functions."
    )
},
{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio ayuda a proteger secretos utilizados por aplicaciones?",
    "opciones": [
        "AWS Secrets Manager",
        "SNS",
        "CloudFront",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Secrets Manager\n\n"
        "📖 ¿Qué es?\n"
        "Servicio utilizado para almacenar y proteger contraseñas, tokens, credenciales y claves API.\n\n"
        "📖 Conceptos importantes\n"
        "- Cifrado con KMS.\n"
        "- Rotación automática.\n"
        "- Gestión centralizada.\n"
        "- Control mediante IAM.\n\n"
        "📖 Beneficios o características\n"
        "- Mayor seguridad.\n"
        "- Menor exposición de secretos.\n"
        "- Automatización.\n"
        "- Cumplimiento de buenas prácticas.\n\n"
        "💡 Ejemplo real\n"
        "Una API obtiene automáticamente sus credenciales desde Secrets Manager.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- SNS es mensajería.\n"
        "- CloudFront es CDN.\n"
        "- Athena consulta datos.\n\n"
        "🎯 Tip de examen AWS\n"
        "Credenciales seguras = Secrets Manager."
    )
},
{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio permite conectar redes locales con AWS mediante VPN?",
    "opciones": [
        "AWS Site-to-Site VPN",
        "CloudTrail",
        "Athena",
        "DynamoDB"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Site-to-Site VPN\n\n"
        "📖 ¿Qué es?\n"
        "Servicio que crea una conexión VPN cifrada entre una red corporativa local y AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Conexión cifrada.\n"
        "- Comunicación segura.\n"
        "- Integración con VPC.\n"
        "- Uso de Internet pública.\n\n"
        "📖 Beneficios o características\n"
        "- Menor costo que enlaces dedicados.\n"
        "- Conectividad híbrida.\n"
        "- Implementación rápida.\n"
        "- Seguridad en tránsito.\n\n"
        "💡 Ejemplo real\n"
        "Una empresa conecta su oficina física a AWS mediante una VPN segura.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail registra eventos.\n"
        "- Athena consulta datos.\n"
        "- DynamoDB es una base de datos NoSQL.\n\n"
        "🎯 Tip de examen AWS\n"
        "VPN entre on-premises y AWS = Site-to-Site VPN."
    )
},
{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Cuál es el servicio recomendado para centralizar eventos de seguridad provenientes de múltiples cuentas AWS?",
    "opciones": [
        "AWS Security Hub",
        "EBS",
        "CloudFront",
        "Route 53"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Security Hub\n\n"
        "📖 ¿Qué es?\n"
        "AWS Security Hub consolida hallazgos y eventos de seguridad provenientes de múltiples servicios y cuentas AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Seguridad centralizada.\n"
        "- Multi-cuenta.\n"
        "- Integración con GuardDuty, Inspector y Macie.\n"
        "- Gestión de cumplimiento.\n\n"
        "📖 Beneficios o características\n"
        "- Visibilidad unificada.\n"
        "- Menor complejidad de monitoreo.\n"
        "- Priorización de riesgos.\n"
        "- Mejora la gobernanza.\n\n"
        "💡 Ejemplo real\n"
        "Una organización revisa hallazgos de cientos de cuentas AWS desde un único dashboard.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- EBS es almacenamiento.\n"
        "- CloudFront distribuye contenido.\n"
        "- Route 53 administra DNS.\n\n"
        "🎯 Tip de examen AWS\n"
        "Centralizar hallazgos de seguridad = Security Hub."
    )
},

{
    "nivel": "Facil",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio permite ejecutar aplicaciones sin aprovisionar servidores?",
    "opciones": [
        "AWS Lambda",
        "Amazon EC2",
        "Amazon EBS",
        "Amazon RDS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Lambda\n\n"
        "📖 ¿Qué es?\n"
        "AWS Lambda es un servicio serverless que ejecuta código automáticamente en respuesta a eventos sin necesidad de administrar servidores.\n\n"
        "📖 Conceptos importantes\n"
        "- Ejecución basada en eventos.\n"
        "- Escalado automático.\n"
        "- Pago por ejecución.\n"
        "- Integración con múltiples servicios AWS.\n\n"
        "📖 Beneficios o características\n"
        "- No administrar infraestructura.\n"
        "- Escalabilidad automática.\n"
        "- Costos optimizados.\n"
        "- Alta disponibilidad.\n\n"
        "💡 Ejemplo real\n"
        "Cada vez que una imagen es cargada en S3, Lambda puede redimensionarla automáticamente.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- EC2 requiere administrar servidores.\n"
        "- EBS proporciona almacenamiento.\n"
        "- RDS proporciona bases de datos.\n\n"
        "🎯 Tip de examen AWS\n"
        "Serverless + eventos = AWS Lambda."
    )
},
{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué característica de Amazon S3 protege archivos eliminados accidentalmente?",
    "opciones": [
        "Versioning",
        "CloudTrail",
        "Edge Locations",
        "Savings Plans"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Versioning\n\n"
        "📖 ¿Qué es?\n"
        "Versioning permite almacenar múltiples versiones de un mismo objeto dentro de Amazon S3.\n\n"
        "📖 Conceptos importantes\n"
        "- Conserva versiones anteriores.\n"
        "- Protege contra sobrescrituras accidentales.\n"
        "- Permite recuperar información eliminada.\n"
        "- Compatible con replicación.\n\n"
        "📖 Beneficios o características\n"
        "- Recuperación sencilla.\n"
        "- Protección de datos.\n"
        "- Historial de cambios.\n"
        "- Mayor resiliencia.\n\n"
        "💡 Ejemplo real\n"
        "Un usuario elimina un archivo por error y lo recupera desde una versión anterior almacenada en S3.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail registra eventos.\n"
        "- Edge Locations distribuyen contenido.\n"
    )
},

{
    "nivel": "Medio",
    "categoria": "Database",
    "pregunta": "¿Qué servicio ofrece una base de datos relacional compatible con MySQL desarrollada por AWS?",
    "opciones": [
        "Amazon Aurora",
        "Amazon DynamoDB",
        "Athena",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Aurora\n\n"

        "📖 ¿Qué es Amazon Aurora?\n"
        "Amazon Aurora es una base de datos relacional administrada por AWS "
        "compatible con MySQL y PostgreSQL. Está diseñada para ofrecer "
        "mayor rendimiento, disponibilidad y escalabilidad que las bases "
        "de datos tradicionales.\n\n"

        "📖 Conceptos importantes:\n"
        "- Compatible con MySQL y PostgreSQL.\n"
        "- Servicio totalmente administrado por AWS.\n"
        "- Replicación automática de datos.\n"
        "- Alta disponibilidad mediante múltiples zonas de disponibilidad.\n"
        "- Puede escalar según las necesidades de la aplicación.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación de comercio electrónico puede utilizar Aurora "
        "para almacenar información de clientes, pedidos e inventario "
        "sin administrar servidores de base de datos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- DynamoDB es una base de datos NoSQL.\n"
        "- Athena permite consultar datos usando SQL sin administrar infraestructura.\n"
        "- EFS es un sistema de archivos compartido.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona una base de datos relacional administrada, "
        "compatible con MySQL o PostgreSQL y optimizada por AWS, "
        "la respuesta suele ser Amazon Aurora."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Cuál es la práctica recomendada para proteger usuarios IAM?",
    "opciones": [
        "Habilitar MFA",
        "Compartir contraseñas",
        "Usar la cuenta Root diariamente",
        "Eliminar políticas"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Habilitar MFA\n\n"

        "📖 ¿Qué es MFA?\n"
        "Multi-Factor Authentication (MFA) agrega una capa adicional "
        "de seguridad solicitando un segundo factor de autenticación "
        "además de la contraseña.\n\n"

        "📖 Conceptos importantes:\n"
        "- Algo que conoces: contraseña.\n"
        "- Algo que posees: dispositivo MFA o aplicación autenticadora.\n"
        "- Reduce el riesgo de accesos no autorizados.\n"
        "- Es especialmente importante para cuentas privilegiadas.\n\n"

        "💡 Ejemplo real:\n"
        "Aunque un atacante obtenga la contraseña de un usuario, "
        "no podrá acceder sin el código generado por el dispositivo MFA.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Compartir contraseñas es una mala práctica de seguridad.\n"
        "- La cuenta Root no debe utilizarse para tareas diarias.\n"
        "- Eliminar políticas no mejora la protección de los usuarios.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando AWS pregunta por una práctica recomendada de seguridad, "
        "MFA casi siempre aparece entre las respuestas correctas."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Architecture",
    "pregunta": "¿Cuál de los siguientes es un pilar del AWS Well-Architected Framework?",
    "opciones": [
        "Seguridad",
        "Marketing",
        "Ventas",
        "Recursos Humanos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Seguridad\n\n"

        "📖 ¿Qué es el AWS Well-Architected Framework?\n"
        "Es un conjunto de mejores prácticas diseñado por AWS para ayudar "
        "a construir arquitecturas seguras, eficientes, resilientes y "
        "optimizadas en la nube.\n\n"

        "📖 Pilares del Well-Architected Framework:\n"
        "- Excelencia Operacional.\n"
        "- Seguridad.\n"
        "- Confiabilidad.\n"
        "- Eficiencia del Rendimiento.\n"
        "- Optimización de Costos.\n"
        "- Sostenibilidad.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa que diseña una nueva aplicación en AWS puede utilizar "
        "estos pilares para evaluar si la solución es segura, confiable "
        "y rentable.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Marketing no es un pilar del framework.\n"
        "- Ventas no forma parte de la arquitectura AWS.\n"
        "- Recursos Humanos tampoco es un pilar oficial.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Aprende los seis pilares del Well-Architected Framework; "
        "aparecen con frecuencia en el examen Practitioner."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio AWS administra usuarios y permisos?",
    "opciones": [
        "IAM",
        "S3",
        "EC2",
        "Lambda"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS IAM\n\n"

        "📖 ¿Qué es IAM?\n"
        "IAM (Identity and Access Management) es el servicio que permite "
        "administrar identidades y controlar el acceso a los recursos de AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Usuarios: identidades para personas.\n"
        "- Grupos: conjunto de usuarios.\n"
        "- Roles: permisos temporales para servicios o usuarios.\n"
        "- Policies: documentos que definen permisos.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede otorgar acceso de solo lectura al equipo de "
        "auditoría y permisos administrativos al equipo de infraestructura.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- S3 es almacenamiento de objetos.\n"
        "- EC2 proporciona servidores virtuales.\n"
        "- Lambda ejecuta funciones sin servidores.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona usuarios, permisos, autenticación o "
        "autorización, normalmente la respuesta será IAM."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué permite agrupar usuarios con permisos similares?",
    "opciones": [
        "Groups",
        "Buckets",
        "Clusters",
        "Subnets"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: IAM Groups\n\n"

        "📖 ¿Qué son los Groups?\n"
        "Los grupos de IAM permiten reunir varios usuarios y asignarles "
        "los mismos permisos de manera centralizada.\n\n"

        "📖 Conceptos importantes:\n"
        "- Un grupo puede contener múltiples usuarios.\n"
        "- Los permisos se asignan al grupo mediante políticas.\n"
        "- Facilita la administración de accesos.\n"
        "- Los usuarios heredan los permisos del grupo.\n\n"

        "💡 Ejemplo real:\n"
        "Puede existir un grupo llamado Desarrolladores con acceso a "
        "entornos de prueba y otro grupo llamado Administradores con "
        "permisos más amplios.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Bucket es un contenedor de objetos en S3.\n"
        "- Cluster es un conjunto de recursos de procesamiento.\n"
        "- Subnet es una división lógica de una red VPC.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando varios usuarios necesitan exactamente los mismos permisos, "
        "la práctica recomendada es utilizar IAM Groups."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué documento define permisos en IAM?",
    "opciones": [
        "Policy",
        "Bucket",
        "AMI",
        "Snapshot"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: IAM Policy\n\n"

        "📖 ¿Qué es una Policy?\n"
        "Una política de IAM es un documento JSON que define qué acciones "
        "están permitidas o denegadas sobre recursos específicos de AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Se escriben en formato JSON.\n"
        "- Definen permisos Allow o Deny.\n"
        "- Pueden asociarse a usuarios, grupos o roles.\n"
        "- Implementan el principio de mínimo privilegio.\n\n"

        "💡 Ejemplo real:\n"
        "Una política puede permitir únicamente leer objetos de un bucket "
        "S3 sin autorizar su eliminación o modificación.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Bucket pertenece a Amazon S3.\n"
        "- AMI es una plantilla para crear instancias EC2.\n"
        "- Snapshot es una copia de seguridad de almacenamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Usuario, Grupo y Rol obtienen permisos mediante Policies. "
        "Si preguntan dónde se definen los permisos, la respuesta será Policy."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué método proporciona una segunda capa de autenticación?",
    "opciones": [
        "MFA",
        "S3",
        "Athena",
        "CloudFront"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: MFA\n\n"

        "📖 ¿Qué es MFA?\n"
        "Multi-Factor Authentication (MFA) es un mecanismo de seguridad "
        "que requiere más de un método de verificación antes de permitir "
        "el acceso a una cuenta o recurso.\n\n"

        "📖 Conceptos importantes:\n"
        "- Primer factor: algo que conoces (contraseña).\n"
        "- Segundo factor: algo que tienes (token o aplicación autenticadora).\n"
        "- Reduce significativamente el riesgo de accesos no autorizados.\n"
        "- Es una práctica recomendada para usuarios IAM y la cuenta Root.\n\n"

        "💡 Ejemplo real:\n"
        "Después de ingresar usuario y contraseña, AWS solicita un código "
        "temporal generado por una aplicación como Google Authenticator "
        "o Microsoft Authenticator.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Amazon S3 es un servicio de almacenamiento de objetos.\n"
        "- Amazon Athena permite consultar datos usando SQL.\n"
        "- Amazon CloudFront es una red de distribución de contenido (CDN).\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona doble autenticación, verificación en dos pasos "
        "o segunda capa de seguridad, la respuesta normalmente será MFA."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Security",
    "pregunta": "¿Cuál es una mejor práctica de seguridad recomendada por AWS?",
    "opciones": [
        "Aplicar mínimo privilegio",
        "Compartir contraseñas",
        "Usar root diariamente",
        "Desactivar MFA"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Aplicar mínimo privilegio\n\n"

        "📖 ¿Qué es el principio de mínimo privilegio?\n"
        "Consiste en otorgar únicamente los permisos necesarios para "
        "realizar una tarea específica y nada más. Es una de las mejores "
        "prácticas de seguridad recomendadas por AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Reduce la superficie de ataque.\n"
        "- Limita el impacto de errores humanos.\n"
        "- Minimiza riesgos en caso de compromiso de una cuenta.\n"
        "- Se implementa mediante políticas IAM.\n\n"

        "💡 Ejemplo real:\n"
        "Un analista que necesita consultar información almacenada en S3 "
        "debería recibir permisos de lectura, pero no permisos para borrar "
        "o modificar los archivos.\n\n"

        "📖 Relación con IAM:\n"
        "- Usuarios, grupos y roles reciben permisos mediante Policies.\n"
        "- Las Policies deben otorgar solamente los accesos requeridos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Compartir contraseñas es una mala práctica de seguridad.\n"
        "- La cuenta Root no debe utilizarse para actividades diarias.\n"
        "- MFA debe habilitarse, no desactivarse.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando la pregunta incluya 'mejor práctica de seguridad', "
        "'menor riesgo' o 'acceso mínimo necesario', la respuesta suele "
        "estar relacionada con el principio de mínimo privilegio."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué significa VPC?",
    "opciones": [
        "Virtual Private Cloud",
        "Virtual Public Cloud",
        "Virtual Performance Cloud",
        "Variable Private Cloud"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Virtual Private Cloud\n\n"
        "📖 ¿Qué es?\n"
        "Amazon VPC (Virtual Private Cloud) permite crear una red virtual privada y aislada dentro de AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Aislamiento de red.\n"
        "- Control de direccionamiento IP.\n"
        "- Subnets públicas y privadas.\n"
        "- Tablas de rutas.\n"
        "- Security Groups y NACLs.\n\n"
        "📖 Beneficios o características\n"
        "- Mayor seguridad.\n"
        "- Control total de la red.\n"
        "- Integración con servicios AWS.\n"
        "- Segmentación de recursos.\n\n"
        "💡 Ejemplo real\n"
        "Una empresa puede ubicar servidores web en subnets públicas y bases de datos en subnets privadas.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Virtual Public Cloud no existe.\n"
        "- Virtual Performance Cloud no existe.\n"
        "- Variable Private Cloud no existe.\n\n"
        "🎯 Tip de examen AWS\n"
        "Red privada dentro de AWS = VPC."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué componente conecta una VPC a Internet?",
    "opciones": [
        "Internet Gateway",
        "IAM",
        "CloudTrail",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Internet Gateway\n\n"
        "📖 ¿Qué es?\n"
        "Internet Gateway es el componente que permite la comunicación entre una VPC e Internet.\n\n"
        "📖 Conceptos importantes\n"
        "- Se adjunta a una VPC.\n"
        "- Permite tráfico entrante y saliente.\n"
        "- Funciona junto con Route Tables.\n"
        "- Administrado por AWS.\n\n"
        "📖 Beneficios o características\n"
        "- Acceso público a recursos.\n"
        "- Escalabilidad automática.\n"
        "- Alta disponibilidad.\n"
        "- Fácil administración.\n\n"
        "💡 Ejemplo real\n"
        "Una instancia EC2 pública necesita un Internet Gateway para ser accesible desde Internet.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- IAM administra permisos.\n"
        "- CloudTrail audita acciones.\n"
        "- SNS envía notificaciones.\n\n"
        "🎯 Tip de examen AWS\n"
        "Acceso a Internet desde una VPC = Internet Gateway."
    )
},

{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué componente protege una instancia EC2?",
    "opciones": [
        "Security Group",
        "Route Table",
        "Athena",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Security Group\n\n"
        "📖 ¿Qué es?\n"
        "Un Security Group es un firewall virtual que controla tráfico entrante y saliente para recursos AWS como EC2.\n\n"
        "📖 Conceptos importantes\n"
        "- Seguridad a nivel de instancia.\n"
        "- Reglas Allow.\n"
        "- Stateful.\n"
        "- Control de puertos y protocolos.\n\n"
        "📖 Beneficios o características\n"
        "- Protección de recursos.\n"
        "- Administración sencilla.\n"
        "- Seguridad granular.\n"
        "- Integración con VPC.\n\n"
        "💡 Ejemplo real\n"
        "Permitir únicamente conexiones HTTPS por el puerto 443 hacia un servidor web.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Route Table administra rutas.\n"
        "- Athena consulta datos.\n"
        "- EFS proporciona almacenamiento.\n\n"
        "🎯 Tip de examen AWS\n"
        "Firewall para EC2 = Security Group."
    )
},
{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué elemento divide una VPC en segmentos lógicos?",
    "opciones": [
        "Subnet",
        "Bucket",
        "Role",
        "Policy"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Subnet\n\n"
        "📖 ¿Qué es?\n"
        "Una Subnet es un segmento lógico de una VPC donde se despliegan recursos AWS.\n\n"
        "📖 Conceptos importantes\n"
        "- Puede ser pública o privada.\n"
        "- Pertenece a una Availability Zone.\n"
        "- Utiliza un rango CIDR.\n"
        "- Facilita segmentación de red.\n\n"
        "📖 Beneficios o características\n"
        "- Aislamiento de recursos.\n"
        "- Mejor seguridad.\n"
        "- Organización de infraestructura.\n"
        "- Flexibilidad de diseño.\n\n"
        "💡 Ejemplo real\n"
        "Los servidores web pueden ubicarse en una subnet pública mientras la base de datos permanece en una privada.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Bucket almacena objetos.\n"
        "- Role delega permisos.\n"
        "- Policy define permisos.\n\n"
        "🎯 Tip de examen AWS\n"
        "Segmento lógico de una VPC = Subnet."
    )
},
{
    "nivel": "Dificil",
    "categoria": "Networking",
    "pregunta": "¿Qué componente determina hacia dónde se dirige el tráfico de red?",
    "opciones": [
        "Route Table",
        "IAM",
        "Macie",
        "KMS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Route Table\n\n"
        "📖 ¿Qué es?\n"
        "Una Route Table contiene reglas que determinan el destino del tráfico dentro de una VPC.\n\n"
        "📖 Conceptos importantes\n"
        "- Define rutas.\n"
        "- Controla tráfico de red.\n"
        "- Se asocia a subnets.\n"
        "- Puede enrutar a Internet Gateway, NAT Gateway o VPN.\n\n"
        "📖 Beneficios o características\n"
        "- Control del flujo de tráfico.\n"
        "- Flexibilidad de diseño.\n"
        "- Segmentación de red.\n"
        "- Integración con componentes VPC.\n\n"
        "💡 Ejemplo real\n"
        "Una subnet pública envía tráfico a Internet mediante una ruta asociada a un Internet Gateway.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- IAM administra accesos.\n"
        "- Macie descubre datos sensibles.\n"
        "- KMS administra claves.\n\n"
        "🎯 Tip de examen AWS\n"
        "Rutas de red dentro de VPC = Route Table."
    )
},
{
    "nivel": "Facil",
    "categoria": "Storage",
    "pregunta": "¿Cuál es la clase de almacenamiento más utilizada en Amazon S3?",
    "opciones": [
        "S3 Standard",
        "Glacier Deep Archive",
        "S3 One Zone",
        "EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: S3 Standard\n\n"
        "📖 ¿Qué es?\n"
        "S3 Standard es la clase de almacenamiento predeterminada para datos de acceso frecuente.\n\n"
        "📖 Conceptos importantes\n"
        "- Acceso frecuente.\n"
        "- Alta disponibilidad.\n"
        "- Alta durabilidad.\n"
        "- Baja latencia.\n\n"
        "📖 Beneficios o características\n"
        "- Acceso rápido.\n"
        "- Ideal para aplicaciones activas.\n"
        "- Escalabilidad masiva.\n"
        "- Disponibilidad del 99.99%.\n\n"
        "💡 Ejemplo real\n"
        "Imágenes, documentos y contenido web utilizados diariamente por usuarios.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- Glacier Deep Archive es archivado.\n"
        "- S3 One Zone almacena en una sola AZ.\n"
        "- EBS es almacenamiento de bloques.\n\n"
        "🎯 Tip de examen AWS\n"
        "Acceso frecuente = S3 Standard."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué característica mueve automáticamente objetos entre clases de almacenamiento?",
    "opciones": [
        "Lifecycle Policies",
        "IAM",
        "Route 53",
        "Inspector"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Lifecycle Policies\n\n"
        "📖 ¿Qué es?\n"
        "Las Lifecycle Policies permiten automatizar la transición o eliminación de objetos en Amazon S3 según reglas definidas por el usuario.\n\n"
        "📖 Conceptos importantes\n"
        "- Administración automática.\n"
        "- Optimización de costos.\n"
        "- Transición entre clases S3.\n"
        "- Eliminación programada.\n\n"
        "📖 Beneficios o características\n"
        "- Reduce costos de almacenamiento.\n"
        "- Automatiza tareas repetitivas.\n"
        "- Facilita la gestión del ciclo de vida.\n"
        "- Reduce errores manuales.\n\n"
        "💡 Ejemplo real\n"
        "Después de 30 días los archivos pasan de S3 Standard a S3 Standard-IA y luego a Glacier.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- IAM administra permisos.\n"
        "- Route 53 administra DNS.\n"
        "- Inspector analiza vulnerabilidades.\n\n"
        "🎯 Tip de examen AWS\n"
        "Mover objetos automáticamente entre clases de almacenamiento = Lifecycle Policies."
    )
},
{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué función replica objetos automáticamente a otra región?",
    "opciones": [
        "Cross Region Replication",
        "CloudTrail",
        "Athena",
        "ELB"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Cross Region Replication\n\n"
        "📖 ¿Qué es?\n"
        "Cross Region Replication (CRR) replica automáticamente objetos de un bucket S3 hacia otro bucket ubicado en una región diferente.\n\n"
        "📖 Conceptos importantes\n"
        "- Replicación entre regiones.\n"
        "- Protección ante desastres.\n"
        "- Mayor disponibilidad.\n"
        "- Requiere Versioning habilitado.\n\n"
        "📖 Beneficios o características\n"
        "- Recuperación ante desastres.\n"
        "- Distribución global de datos.\n"
        "- Mayor resiliencia.\n"
        "- Cumplimiento normativo.\n\n"
        "💡 Ejemplo real\n"
        "Un bucket en us-east-1 replica automáticamente información crítica hacia eu-west-1.\n\n"
        "❌ Por qué las demás son incorrectas\n"
        "- CloudTrail registra actividades.\n"
        "- Athena consulta datos.\n"
        "- ELB distribuye tráfico.\n\n"
        "🎯 Tip de examen AWS\n"
    )
},

{
    "nivel": "Dificil",
    "categoria": "Storage",
    "pregunta": "¿Qué característica evita eliminar objetos antes de un período definido?",
    "opciones": [
        "Object Lock",
        "Auto Scaling",
        "SNS",
        "CloudFormation"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon S3 Object Lock\n\n"

        "📖 ¿Qué es Object Lock?\n"
        "Amazon S3 Object Lock permite proteger objetos contra modificaciones "
        "o eliminaciones durante un período de retención definido. Ayuda a "
        "cumplir requisitos regulatorios y a proteger información crítica.\n\n"

        "📖 Conceptos importantes:\n"
        "- Evita la eliminación accidental o malintencionada.\n"
        "- Permite establecer períodos de retención.\n"
        "- Soporta el modo Governance.\n"
        "- Soporta el modo Compliance.\n"
        "- Es útil para requisitos legales y auditorías.\n\n"

        "💡 Ejemplo real:\n"
        "Una entidad financiera puede almacenar registros obligatorios por "
        "varios años garantizando que nadie pueda modificarlos o eliminarlos "
        "antes de la fecha establecida.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Auto Scaling aumenta o reduce recursos automáticamente.\n"
        "- SNS es un servicio de mensajería y notificaciones.\n"
        "- CloudFormation automatiza el aprovisionamiento de infraestructura.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de proteger datos contra eliminación, "
        "retención obligatoria o cumplimiento normativo, la respuesta "
        "normalmente será S3 Object Lock."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Storage",
    "pregunta": "¿Qué característica acelera cargas y descargas utilizando Edge Locations?",
    "opciones": [
        "Transfer Acceleration",
        "Versioning",
        "IAM",
        "Multi-AZ"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: S3 Transfer Acceleration\n\n"

        "📖 ¿Qué es Transfer Acceleration?\n"
        "Es una característica de Amazon S3 que utiliza la red global de "
        "AWS y las Edge Locations para acelerar la transferencia de datos "
        "entre usuarios y un bucket S3.\n\n"

        "📖 Conceptos importantes:\n"
        "- Utiliza la infraestructura global de AWS.\n"
        "- Reduce tiempos de carga y descarga.\n"
        "- Beneficia especialmente a usuarios ubicados lejos de la región AWS.\n"
        "- Funciona con buckets S3 habilitados para esta característica.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa con usuarios en varios países puede acelerar la carga "
        "de archivos grandes hacia un bucket S3 utilizando la ubicación "
        "de borde más cercana al usuario.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Versioning conserva versiones anteriores de objetos.\n"
        "- IAM administra identidades y permisos.\n"
        "- Multi-AZ es una característica de alta disponibilidad utilizada "
        "en otros servicios como RDS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si aparecen términos como Edge Locations, transferencias globales, "
        "cargas más rápidas o aceleración de datos en S3, piensa en "
        "Transfer Acceleration."
    )
},

{
    "nivel": "Facil",
    "categoria": "Billing",
    "pregunta": "¿Qué modelo de precios permite pagar únicamente por el uso real?",
    "opciones": [
        "On-Demand",
        "Reserved",
        "Spot",
        "Enterprise"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: On-Demand\n\n"

        "📖 ¿Qué es On-Demand?\n"
        "El modelo On-Demand permite utilizar recursos de AWS y pagar "
        "únicamente por el consumo realizado, sin compromisos a largo plazo "
        "ni pagos anticipados.\n\n"

        "📖 Conceptos importantes:\n"
        "- No requiere contratos de uno o tres años.\n"
        "- Ofrece máxima flexibilidad.\n"
        "- Ideal para cargas de trabajo variables.\n"
        "- Se factura según el uso real de recursos.\n\n"

        "💡 Ejemplo real:\n"
        "Una startup puede lanzar una aplicación en EC2 y pagar solamente "
        "por las horas utilizadas sin comprometerse a una capacidad fija.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Reserved ofrece descuentos a cambio de un compromiso.\n"
        "- Spot utiliza capacidad no utilizada con grandes descuentos.\n"
        "- Enterprise no es un modelo de compra de capacidad de AWS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona flexibilidad, ausencia de compromiso o "
        "pago por uso, la respuesta normalmente será On-Demand."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué opción proporciona descuentos a cambio de un compromiso de uno o tres años?",
    "opciones": [
        "Reserved Instances",
        "CloudTrail",
        "Route 53",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Reserved Instances\n\n"

        "📖 ¿Qué son las Reserved Instances?\n"
        "Son una opción de compra que permite obtener descuentos "
        "significativos en comparación con On-Demand a cambio de un "
        "compromiso de uso de uno o tres años.\n\n"

        "📖 Conceptos importantes:\n"
        "- Reducen costos a largo plazo.\n"
        "- Requieren compromiso de capacidad o uso.\n"
        "- Son ideales para cargas de trabajo predecibles.\n"
        "- Frecuentemente aparecen en preguntas de optimización de costos.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa que ejecuta servidores las 24 horas del día durante "
        "todo el año puede reducir considerablemente sus costos utilizando "
        "Reserved Instances.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- CloudTrail registra actividades y llamadas API.\n"
        "- Route 53 proporciona servicios DNS.\n"
        "- IAM administra usuarios, roles y permisos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la carga de trabajo es estable y el objetivo es ahorrar dinero "
        "a largo plazo, Reserved Instances suele ser la respuesta correcta."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Cuál herramienta ayuda a estimar costos antes de migrar a AWS?",
    "opciones": [
        "AWS Pricing Calculator",
        "SNS",
        "EC2",
        "CloudFront"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Pricing Calculator\n\n"

        "📖 ¿Qué es AWS Pricing Calculator?\n"
        "Es una herramienta que permite estimar los costos de servicios AWS "
        "antes de implementar una solución o realizar una migración a la nube.\n\n"

        "📖 Conceptos importantes:\n"
        "- Permite crear estimaciones detalladas.\n"
        "- Calcula costos de múltiples servicios.\n"
        "- Ayuda a planificar presupuestos.\n"
        "- Facilita comparaciones entre diferentes arquitecturas.\n\n"

        "💡 Ejemplo real:\n"
        "Antes de migrar una aplicación corporativa, un arquitecto puede "
        "estimar cuánto costarán las instancias EC2, bases de datos, "
        "almacenamiento y transferencia de datos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- SNS es un servicio de mensajería y notificaciones.\n"
        "- EC2 proporciona capacidad de cómputo.\n"
        "- CloudFront distribuye contenido mediante una CDN.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando la pregunta mencione estimación, planificación de costos "
        "o evaluación previa a una migración, la respuesta será "
        "AWS Pricing Calculator."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué herramienta compara costos entre AWS y una infraestructura local?",
    "opciones": [
        "TCO Calculator",
        "Athena",
        "Macie",
        "GuardDuty"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS TCO Calculator\n\n"

        "📖 ¿Qué es la TCO Calculator?\n"
        "La AWS Total Cost of Ownership (TCO) Calculator ayuda a comparar "
        "los costos de una infraestructura local (on-premises) con una "
        "infraestructura equivalente en AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- TCO significa Total Cost of Ownership.\n"
        "- Analiza costos de hardware, energía, espacio físico y mantenimiento.\n"
        "- Ayuda a justificar proyectos de migración a la nube.\n"
        "- Facilita la toma de decisiones financieras y tecnológicas.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa que opera servidores físicos en su centro de datos "
        "puede comparar sus costos actuales frente al costo estimado de "
        "migrar esas cargas de trabajo a AWS.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Athena permite consultar datos utilizando SQL.\n"
        "- Macie ayuda a identificar datos sensibles.\n"
        "- GuardDuty detecta amenazas y actividades sospechosas.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona análisis financiero, migración desde "
        "infraestructura local o comparación de costos, piensa en "
        "la AWS TCO Calculator."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Billing",
    "pregunta": "¿Qué característica permite consolidar la facturación de múltiples cuentas?",
    "opciones": [
        "AWS Organizations",
        "VPC",
        "CloudWatch",
        "EC2"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Organizations\n\n"

        "📖 ¿Qué es AWS Organizations?\n"
        "AWS Organizations permite administrar múltiples cuentas AWS "
        "de forma centralizada, simplificando la gobernanza, la seguridad "
        "y la facturación.\n\n"

        "📖 Conceptos importantes:\n"
        "- Administración centralizada de cuentas.\n"
        "- Facturación consolidada.\n"
        "- Aplicación de políticas organizacionales.\n"
        "- Separación de entornos como producción, pruebas y desarrollo.\n"
        "- Compartición de beneficios de precios entre cuentas.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede tener cuentas separadas para desarrollo, "
        "pruebas y producción, pero recibir una única factura consolidada.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- VPC proporciona redes privadas en AWS.\n"
        "- CloudWatch monitorea recursos y aplicaciones.\n"
        "- EC2 ofrece capacidad de cómputo mediante servidores virtuales.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si aparecen términos como múltiples cuentas, gobierno "
        "centralizado o facturación consolidada, la respuesta suele ser "
        "AWS Organizations."
    )
},

{
    "nivel": "Facil",
    "categoria": "Serverless",
    "pregunta": "¿Qué servicio permite publicar APIs para aplicaciones serverless?",
    "opciones": [
        "API Gateway",
        "EFS",
        "Athena",
        "S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon API Gateway\n\n"

        "📖 ¿Qué es Amazon API Gateway?\n"
        "Es un servicio administrado que permite crear, publicar, proteger "
        "y monitorear APIs para aplicaciones modernas y arquitecturas serverless.\n\n"

        "📖 Conceptos importantes:\n"
        "- Publica APIs REST y HTTP.\n"
        "- Se integra fácilmente con AWS Lambda.\n"
        "- Permite autenticación y control de acceso.\n"
        "- Puede gestionar miles de solicitudes por segundo.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación móvil puede enviar solicitudes a una API "
        "publicada en API Gateway que posteriormente ejecuta funciones Lambda.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- EFS es almacenamiento compartido basado en archivos.\n"
        "- Athena se utiliza para consultas SQL sobre datos.\n"
        "- S3 es almacenamiento de objetos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona APIs, endpoints HTTP o integración "
        "con Lambda, normalmente la respuesta será API Gateway."
    )
},

{
    "nivel": "Medio",
    "categoria": "Serverless",
    "pregunta": "¿Qué servicio permite programar eventos y automatizaciones?",
    "opciones": [
        "Amazon EventBridge",
        "CloudFront",
        "Inspector",
        "RDS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon EventBridge\n\n"

        "📖 ¿Qué es Amazon EventBridge?\n"
        "EventBridge es un servicio de integración basado en eventos que "
        "permite detectar cambios en AWS y ejecutar acciones automáticas "
        "cuando ocurren determinados eventos.\n\n"

        "📖 Conceptos importantes:\n"
        "- Arquitectura orientada a eventos.\n"
        "- Permite crear reglas automáticas.\n"
        "- Puede programar tareas recurrentes.\n"
        "- Se integra con numerosos servicios AWS.\n"
        "- Puede activar funciones Lambda, Step Functions y otros servicios.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede programar una función Lambda para ejecutarse "
        "cada noche y generar reportes automáticos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- CloudFront distribuye contenido mediante una CDN.\n"
        "- Inspector analiza vulnerabilidades y seguridad.\n"
        "- RDS proporciona bases de datos administradas.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de eventos, programación automática "
        "o respuesta ante cambios en AWS, piensa en EventBridge."
    )
},

{
    "nivel": "Medio",
    "categoria": "Serverless",
    "pregunta": "¿Qué servicio coordina múltiples funciones Lambda en un flujo de trabajo?",
    "opciones": [
        "Step Functions",
        "IAM",
        "SQS",
        "EBS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Step Functions\n\n"

        "📖 ¿Qué es AWS Step Functions?\n"
        "Es un servicio de orquestación que permite coordinar múltiples "
        "servicios AWS, especialmente funciones Lambda, dentro de flujos "
        "de trabajo automatizados.\n\n"

        "📖 Conceptos importantes:\n"
        "- Coordina procesos complejos.\n"
        "- Permite definir secuencias de pasos.\n"
        "- Maneja errores y reintentos automáticamente.\n"
        "- Facilita arquitecturas serverless escalables.\n\n"

        "💡 Ejemplo real:\n"
        "Un proceso de procesamiento de imágenes puede utilizar una "
        "función para cargar archivos, otra para transformarlos y una "
        "tercera para almacenar los resultados.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- IAM administra identidades y permisos.\n"
        "- SQS proporciona colas de mensajes.\n"
        "- EBS es almacenamiento en bloques para EC2.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando la pregunta mencione flujos de trabajo, coordinación de "
        "Lambda o procesos secuenciales, la respuesta suele ser "
        "AWS Step Functions."
    )
},

{
    "nivel": "Medio",
    "categoria": "Serverless",
    "pregunta": "¿Qué servicio permite ejecutar contenedores sin administrar servidores?",
    "opciones": [
        "AWS Fargate",
        "EC2",
        "EBS",
        "Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Fargate\n\n"

        "📖 ¿Qué es AWS Fargate?\n"
        "AWS Fargate es un motor de cómputo serverless para contenedores "
        "que elimina la necesidad de administrar servidores o clústeres.\n\n"

        "📖 Conceptos importantes:\n"
        "- Compatible con Amazon ECS y Amazon EKS.\n"
        "- No requiere administrar instancias EC2.\n"
        "- Escala automáticamente según la demanda.\n"
        "- Se paga únicamente por los recursos utilizados.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede desplegar una aplicación Docker y dejar que "
        "Fargate administre automáticamente la infraestructura subyacente.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- EC2 requiere administrar servidores virtuales.\n"
        "- EBS proporciona almacenamiento en bloques.\n"
        "- Athena permite ejecutar consultas SQL sobre datos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de contenedores sin gestionar servidores "
        "o infraestructura subyacente, la respuesta normalmente será "
        "AWS Fargate."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Serverless",
    "pregunta": "¿Cuál es el principal beneficio del modelo serverless?",
    "opciones": [
        "No administrar servidores",
        "Más almacenamiento",
        "Más regiones",
        "Más usuarios IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: No administrar servidores\n\n"

        "📖 ¿Qué es el modelo serverless?\n"
        "Serverless es un modelo de computación donde AWS administra la "
        "infraestructura subyacente, permitiendo que los desarrolladores "
        "se concentren únicamente en el código y la lógica de negocio.\n\n"

        "📖 Conceptos importantes:\n"
        "- No es necesario administrar servidores.\n"
        "- AWS se encarga del aprovisionamiento y mantenimiento.\n"
        "- Escala automáticamente según la demanda.\n"
        "- Se paga únicamente por el uso real de recursos.\n"
        "- Reduce la complejidad operativa.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación que utiliza AWS Lambda puede procesar miles de "
        "solicitudes sin que el equipo tenga que administrar servidores "
        "o capacidad adicional.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Más almacenamiento no es el objetivo principal de serverless.\n"
        "- Las regiones AWS existen independientemente del modelo serverless.\n"
        "- La cantidad de usuarios IAM no está relacionada con serverless.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona eliminar tareas operativas, "
        "administración de infraestructura o escalado automático, "
        "la respuesta suele estar relacionada con serverless."
    )
},

{
    "nivel": "Facil",
    "categoria": "Architecture",
    "pregunta": "¿Qué significa Alta Disponibilidad?",
    "opciones": [
        "Mantener servicios operativos durante fallos",
        "Reducir almacenamiento",
        "Disminuir usuarios",
        "Reducir permisos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Mantener servicios operativos durante fallos\n\n"

        "📖 ¿Qué es Alta Disponibilidad?\n"
        "La alta disponibilidad es la capacidad de un sistema para "
        "seguir funcionando incluso cuando ocurre una falla en alguno "
        "de sus componentes.\n\n"

        "📖 Conceptos importantes:\n"
        "- Reduce tiempos de interrupción.\n"
        "- Utiliza redundancia de recursos.\n"
        "- Frecuentemente se implementa usando múltiples Availability Zones.\n"
        "- Mejora la experiencia de los usuarios finales.\n\n"

        "💡 Ejemplo real:\n"
        "Si una instancia EC2 falla, otra instancia ubicada en una "
        "zona de disponibilidad diferente puede continuar atendiendo "
        "las solicitudes de los usuarios.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Reducir almacenamiento no mejora la disponibilidad.\n"
        "- La cantidad de usuarios no determina la disponibilidad.\n"
        "- Los permisos IAM no están relacionados con este concepto.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Cuando aparezcan términos como redundancia, múltiples AZ o "
        "continuidad del servicio, piensa en Alta Disponibilidad."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué principio recomienda desacoplar componentes para mejorar escalabilidad?",
    "opciones": [
        "Diseño desacoplado",
        "Diseño monolítico",
        "Root Access",
        "Single AZ"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Diseño desacoplado\n\n"

        "📖 ¿Qué es un diseño desacoplado?\n"
        "Es una estrategia arquitectónica que reduce las dependencias "
        "entre componentes para que cada parte de la aplicación pueda "
        "escalar y evolucionar de forma independiente.\n\n"

        "📖 Conceptos importantes:\n"
        "- Reduce el impacto de fallos en otros componentes.\n"
        "- Facilita el escalado independiente.\n"
        "- Mejora el mantenimiento de aplicaciones.\n"
        "- Es una práctica recomendada por AWS.\n"
        "- Servicios como SQS ayudan a desacoplar aplicaciones.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación web puede enviar mensajes a una cola SQS en lugar "
        "de comunicarse directamente con otro sistema, reduciendo la "
        "dependencia entre ambos componentes.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Un diseño monolítico suele generar más dependencias.\n"
        "- Root Access es un concepto de seguridad.\n"
        "- Single AZ no está relacionado con desacoplamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de reducir dependencias, mejorar escalabilidad "
        "o aumentar resiliencia, normalmente la respuesta será diseño desacoplado."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué estrategia replica información en otra región para recuperación ante desastres?",
    "opciones": [
        "Disaster Recovery",
        "CloudFormation",
        "IAM Group",
        "WAF"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Disaster Recovery\n\n"

        "📖 ¿Qué es Disaster Recovery?\n"
        "Disaster Recovery (DR) es un conjunto de estrategias y "
        "procedimientos diseñados para restaurar sistemas y datos "
        "después de una interrupción grave o desastre.\n\n"

        "📖 Conceptos importantes:\n"
        "- Protege aplicaciones críticas.\n"
        "- Puede utilizar múltiples regiones AWS.\n"
        "- Reduce tiempos de recuperación.\n"
        "- Minimiza la pérdida de datos.\n"
        "- Es un componente clave de la continuidad del negocio.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede replicar bases de datos y respaldos en otra "
        "región para continuar operando si una región completa deja "
        "de estar disponible.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- CloudFormation automatiza infraestructura.\n"
        "- IAM Group administra usuarios y permisos.\n"
        "- WAF protege aplicaciones web contra ataques.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si aparecen términos como recuperación ante desastres, "
        "región secundaria o continuidad del negocio, la respuesta "
        "suele estar relacionada con Disaster Recovery."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Architecture",
    "pregunta": "¿Qué característica permite que una aplicación siga funcionando aunque falle un componente?",
    "opciones": [
        "Fault Tolerance",
        "Budget",
        "Athena",
        "Inspector"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Fault Tolerance\n\n"

        "📖 ¿Qué es Fault Tolerance?\n"
        "La tolerancia a fallos es la capacidad de un sistema para "
        "continuar operando correctamente incluso cuando uno o varios "
        "componentes presentan fallas.\n\n"

        "📖 Conceptos importantes:\n"
        "- El servicio continúa funcionando durante una falla.\n"
        "- Utiliza componentes redundantes.\n"
        "- Minimiza interrupciones para los usuarios.\n"
        "- Es un concepto fundamental de arquitecturas resilientes.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación desplegada en varias Availability Zones puede "
        "seguir atendiendo tráfico aunque una zona completa falle.\n\n"

        "📖 Diferencia con Alta Disponibilidad:\n"
        "- Alta Disponibilidad minimiza interrupciones.\n"
        "- Fault Tolerance busca mantener la operación incluso durante fallos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Budget sirve para controlar costos.\n"
        "- Athena permite realizar consultas SQL.\n"
        "- Inspector realiza evaluaciones de seguridad.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta indica que la aplicación debe seguir funcionando "
        "durante una falla sin afectar a los usuarios, piensa en "
        "Fault Tolerance."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Architecture",
    "pregunta": "¿Cuál es uno de los pilares del Well-Architected Framework?",
    "opciones": [
        "Confiabilidad",
        "Marketing",
        "Ventas",
        "Diseño Gráfico"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Confiabilidad\n\n"

        "📖 ¿Qué es el pilar de Confiabilidad?\n"
        "Confiabilidad (Reliability) es uno de los seis pilares del "
        "AWS Well-Architected Framework y se enfoca en que los sistemas "
        "funcionen correctamente y puedan recuperarse ante fallos.\n\n"

        "📖 Conceptos importantes:\n"
        "- Recuperación automática ante fallos.\n"
        "- Escalabilidad de los recursos.\n"
        "- Pruebas y monitoreo continuo.\n"
        "- Capacidad de adaptación ante cambios de demanda.\n\n"

        "📖 Los seis pilares del Well-Architected Framework:\n"
        "- Excelencia Operacional.\n"
        "- Seguridad.\n"
        "- Confiabilidad.\n"
        "- Eficiencia del Rendimiento.\n"
        "- Optimización de Costos.\n"
        "- Sostenibilidad.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación desplegada en múltiples Availability Zones "
        "mejora su confiabilidad al poder recuperarse rápidamente "
        "ante una falla de infraestructura.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Marketing no es un pilar oficial.\n"
        "- Ventas no forma parte del framework.\n"
        "- Diseño Gráfico no está relacionado con arquitectura AWS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Memoriza los seis pilares del Well-Architected Framework; "
        "AWS suele evaluarlos con frecuencia en el examen Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Qué es una AMI en AWS?",
    "opciones": [
        "Una plantilla para crear instancias EC2",
        "Un balanceador de carga",
        "Una base de datos",
        "Un bucket S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Una plantilla para crear instancias EC2\n\n"

        "📖 ¿Qué es una AMI?\n"
        "AMI significa Amazon Machine Image. Es una plantilla que "
        "contiene toda la información necesaria para lanzar una "
        "instancia EC2.\n\n"

        "📖 ¿Qué contiene una AMI?\n"
        "- Sistema operativo.\n"
        "- Aplicaciones instaladas.\n"
        "- Configuraciones.\n"
        "- Permisos de lanzamiento.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede crear una AMI con Windows Server y "
        "todos los programas corporativos ya instalados. Cada vez "
        "que necesite un nuevo servidor, podrá desplegarlo en minutos.\n\n"

        "❌ Opciones incorrectas:\n"
        "- ELB distribuye tráfico.\n"
        "- Una base de datos almacena información.\n"
        "- S3 almacena objetos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "AMI = Plantilla para crear instancias EC2 rápidamente."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Qué servicio permite crear copias de seguridad de volúmenes EBS?",
    "opciones": [
        "Snapshots",
        "CloudFront",
        "SNS",
        "IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Snapshots\n\n"

        "📖 ¿Qué es un Snapshot?\n"
        "Un Snapshot es una copia de seguridad de un volumen "
        "Amazon EBS.\n\n"

        "📖 Beneficios:\n"
        "- Protección ante pérdida de datos.\n"
        "- Recuperación rápida.\n"
        "- Creación de nuevos volúmenes.\n"
        "- Automatización de respaldos.\n\n"

        "💡 Ejemplo real:\n"
        "Antes de actualizar un servidor crítico, un administrador "
        "puede crear un Snapshot para restaurar el sistema si algo falla.\n\n"

        "📖 Dato importante:\n"
        "Los Snapshots son almacenados por AWS y son incrementales, "
        "por lo que ocupan menos espacio que una copia completa.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Respaldo de EBS = Snapshot."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Cuál es la principal ventaja de las Spot Instances?",
    "opciones": [
        "Menor costo",
        "Mayor almacenamiento",
        "Más permisos",
        "Mayor ancho de banda"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Menor costo\n\n"

        "📖 ¿Qué son las Spot Instances?\n"
        "Son instancias EC2 que utilizan capacidad no utilizada "
        "por AWS.\n\n"

        "📖 Ventajas:\n"
        "- Descuentos muy altos.\n"
        "- Reducción significativa de costos.\n"
        "- Ideales para cargas flexibles.\n\n"

        "⚠️ Consideración importante:\n"
        "AWS puede interrumpir una Spot Instance cuando "
        "necesite recuperar la capacidad.\n\n"

        "💡 Ejemplo real:\n"
        "Procesamiento de datos, análisis científicos o "
        "renderizado de video donde una interrupción no sea crítica.\n\n"

        "❌ Opciones incorrectas:\n"
        "- No ofrecen más almacenamiento.\n"
        "- No aumentan permisos.\n"
        "- No garantizan más ancho de banda.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Máximo ahorro = Spot Instances."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Compute",
    "pregunta": "¿Qué tipo de instancia EC2 es adecuada para cargas de trabajo de memoria intensiva?",
    "opciones": [
        "Memory Optimized",
        "Storage Optimized",
        "General Purpose",
        "Accelerated Computing"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Memory Optimized\n\n"

        "📖 ¿Qué son las instancias Memory Optimized?\n"
        "Son instancias diseñadas para aplicaciones que requieren "
        "grandes cantidades de memoria RAM.\n\n"

        "📖 Casos de uso comunes:\n"
        "- Bases de datos en memoria.\n"
        "- SAP HANA.\n"
        "- Sistemas de caché.\n"
        "- Analítica en tiempo real.\n\n"

        "💡 Ejemplo real:\n"
        "Una base de datos que mantiene la mayor parte de la "
        "información en RAM para responder consultas rápidamente.\n\n"

        "❌ Opciones incorrectas:\n"
        "- Storage Optimized prioriza almacenamiento.\n"
        "- General Purpose es equilibrada.\n"
        "- Accelerated Computing utiliza GPU o hardware especializado.\n\n"

        "🎯 Tip de examen AWS:\n"
        "RAM masiva = Memory Optimized."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Compute",
    "pregunta": "¿Qué almacenamiento se pierde al detener o finalizar una instancia EC2?",
    "opciones": [
        "Instance Store",
        "EBS",
        "EFS",
        "S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Instance Store\n\n"

        "📖 ¿Qué es Instance Store?\n"
        "Es un almacenamiento temporal físicamente conectado "
        "al host donde se ejecuta la instancia EC2.\n\n"

        "📖 Características:\n"
        "- Muy rápido.\n"
        "- Bajo nivel de latencia.\n"
        "- No persistente.\n\n"

        "⚠️ Advertencia importante:\n"
        "Los datos pueden perderse cuando la instancia es detenida, "
        "finalizada o el hardware subyacente falla.\n\n"

        "💡 Ejemplo real:\n"
        "Almacenamiento temporal para cachés o datos que pueden "
        "reconstruirse fácilmente.\n\n"

        "❌ Opciones incorrectas:\n"
        "- EBS es persistente.\n"
        "- EFS es compartido y persistente.\n"
        "- S3 es almacenamiento de objetos persistente.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Temporal y no persistente = Instance Store.\n"
        "Persistente = EBS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio detecta amenazas y actividades maliciosas en una cuenta AWS?",
    "opciones": [
        "Amazon GuardDuty",
        "AWS Config",
        "CloudFormation",
        "Amazon Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon GuardDuty\n\n"

        "📖 ¿Qué es Amazon GuardDuty?\n"
        "Amazon GuardDuty es un servicio de detección inteligente de "
        "amenazas que monitorea continuamente una cuenta AWS para identificar "
        "actividades sospechosas, comportamientos anómalos y posibles ataques.\n\n"

        "📖 Conceptos importantes:\n"
        "- Analiza eventos de AWS CloudTrail.\n"
        "- Supervisa consultas DNS.\n"
        "- Monitorea registros de flujo de VPC.\n"
        "- Utiliza inteligencia artificial y detección de anomalías.\n"
        "- No requiere administrar infraestructura.\n\n"

        "💡 Ejemplo real:\n"
        "Si una credencial comprometida intenta acceder desde una ubicación "
        "inusual o realiza actividades sospechosas, GuardDuty puede generar "
        "una alerta de seguridad.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- AWS Config evalúa configuraciones y cumplimiento.\n"
        "- CloudFormation automatiza infraestructura.\n"
        "- Athena permite consultar datos mediante SQL.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona detección de amenazas, actividad "
        "sospechosa o monitoreo de seguridad, la respuesta suele ser "
        "Amazon GuardDuty."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio ayuda a descubrir datos sensibles almacenados en Amazon S3?",
    "opciones": [
        "Amazon Macie",
        "GuardDuty",
        "Inspector",
        "Shield"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Macie\n\n"

        "📖 ¿Qué es Amazon Macie?\n"
        "Amazon Macie es un servicio de seguridad que utiliza machine "
        "learning para descubrir, clasificar y proteger datos sensibles "
        "almacenados en Amazon S3.\n\n"

        "📖 Conceptos importantes:\n"
        "- Analiza automáticamente buckets S3.\n"
        "- Detecta información personal identificable (PII).\n"
        "- Identifica números de tarjetas de crédito y datos sensibles.\n"
        "- Genera hallazgos y alertas de seguridad.\n"
        "- Ayuda en cumplimiento normativo y auditorías.\n\n"

        "💡 Ejemplo real:\n"
        "Una organización puede utilizar Macie para identificar si "
        "un bucket S3 contiene números de identificación, información "
        "financiera o datos personales expuestos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- GuardDuty detecta amenazas y comportamientos sospechosos.\n"
        "- Inspector analiza vulnerabilidades en cargas de trabajo.\n"
        "- Shield protege contra ataques DDoS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona datos sensibles, privacidad, PII "
        "o descubrimiento de información en S3, piensa en Amazon Macie."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio proporciona protección contra ataques DDoS?",
    "opciones": [
        "AWS Shield",
        "AWS WAF",
        "Macie",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Shield\n\n"

        "📖 ¿Qué es AWS Shield?\n"
        "AWS Shield es un servicio administrado que protege aplicaciones, "
        "sitios web y recursos AWS frente a ataques distribuidos de "
        "denegación de servicio (DDoS).\n\n"

        "📖 Conceptos importantes:\n"
        "- Protección automática contra ataques DDoS.\n"
        "- AWS Shield Standard está incluido sin costo adicional.\n"
        "- AWS Shield Advanced proporciona protección avanzada.\n"
        "- Se integra con CloudFront, Route 53 y Elastic Load Balancing.\n\n"

        "💡 Ejemplo real:\n"
        "Si un sitio web recibe millones de solicitudes maliciosas para "
        "intentar saturarlo, AWS Shield ayuda a mitigar el ataque y "
        "mantener el servicio disponible.\n\n"

        "📖 Diferencia con AWS WAF:\n"
        "- Shield protege contra ataques DDoS.\n"
        "- WAF filtra y bloquea solicitudes HTTP/HTTPS mediante reglas.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- AWS WAF protege aplicaciones web mediante reglas de filtrado.\n"
        "- Macie identifica datos sensibles en S3.\n"
        "- CloudTrail registra eventos y llamadas API.\n\n"

        "🎯 Tip de examen AWS:\n"
        "DDoS = AWS Shield.\n"
        "Filtrado de tráfico web = AWS WAF.\n"
        "Es una diferencia muy común en el examen Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué componente de VPC funciona como firewall a nivel de subnet?",
    "opciones": [
        "Network ACL",
        "Security Group",
        "Internet Gateway",
        "Route Table"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Network ACL\n\n"

        "📖 ¿Qué es una Network ACL?\n"
        "Una Network Access Control List (NACL) es una capa de seguridad "
        "que controla el tráfico entrante y saliente de una subred dentro "
        "de una Amazon VPC.\n\n"

        "📖 Conceptos importantes:\n"
        "- Funciona a nivel de subnet.\n"
        "- Permite reglas Allow y Deny.\n"
        "- Es un firewall sin estado (stateless).\n"
        "- Controla tráfico de entrada y salida.\n"
        "- Complementa la seguridad proporcionada por los Security Groups.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede bloquear rangos completos de direcciones IP "
        "para todas las instancias alojadas en una subnet determinada.\n\n"

        "📖 Diferencia con Security Group:\n"
        "- Network ACL = nivel de subnet.\n"
        "- Security Group = nivel de instancia.\n"
        "- Network ACL = stateless.\n"
        "- Security Group = stateful.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Security Group protege instancias individuales.\n"
        "- Internet Gateway proporciona acceso a Internet.\n"
        "- Route Table define el enrutamiento del tráfico.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Subnet = Network ACL.\n"
        "Instancia = Security Group.\n"
        "Esta distinción aparece con mucha frecuencia en Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué clase de almacenamiento S3 está diseñada para acceso poco frecuente pero rápido cuando se necesita?",
    "opciones": [
        "S3 Standard-IA",
        "Glacier Deep Archive",
        "EBS",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon S3 Standard-IA\n\n"

        "📖 ¿Qué es S3 Standard-IA?\n"
        "S3 Standard-Infrequent Access (IA) es una clase de almacenamiento "
        "diseñada para datos que no se consultan con frecuencia, pero que "
        "deben estar disponibles inmediatamente cuando se necesiten.\n\n"

        "📖 Conceptos importantes:\n"
        "- IA significa Infrequent Access.\n"
        "- Menor costo de almacenamiento que S3 Standard.\n"
        "- Acceso en milisegundos.\n"
        "- Ideal para respaldos y recuperación ante desastres.\n"
        "- Mantiene la misma durabilidad de S3.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede almacenar copias de seguridad mensuales que "
        "normalmente no utiliza, pero que deben recuperarse rápidamente "
        "en caso de una contingencia.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Glacier Deep Archive está pensado para archivado a muy largo plazo.\n"
        "- EBS es almacenamiento en bloques para EC2.\n"
        "- EFS es un sistema de archivos compartido.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Acceso poco frecuente + recuperación inmediata = S3 Standard-IA.\n"
        "Archivado por años + recuperación lenta = Glacier."
    )
},

{
    "nivel": "Facil",
    "categoria": "Global Infrastructure",
    "pregunta": "¿Qué es una Región AWS?",
    "opciones": [
        "Ubicación geográfica que contiene varias Availability Zones",
        "Una subnet",
        "Una VPC",
        "Un centro de datos individual"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Ubicación geográfica que contiene varias Availability Zones\n\n"

        "📖 ¿Qué es una Región AWS?\n"
        "Una Región AWS es una ubicación geográfica independiente donde "
        "AWS opera infraestructura física. Cada región contiene múltiples "
        "Availability Zones conectadas mediante redes de alta velocidad.\n\n"

        "📖 Conceptos importantes:\n"
        "- Cada región está aislada de otras regiones.\n"
        "- Contiene múltiples Availability Zones.\n"
        "- Permite desplegar recursos cerca de los usuarios.\n"
        "- Ayuda a reducir la latencia.\n"
        "- Facilita estrategias de resiliencia y recuperación ante desastres.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa latinoamericana puede desplegar sus recursos en la "
        "región AWS South America (São Paulo) para ofrecer menor latencia "
        "a sus usuarios.\n\n"

        "📖 Relación con Availability Zones:\n"
        "- Región = área geográfica completa.\n"
        "- Availability Zone = uno o más centros de datos dentro de una región.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Una subnet es una división lógica de una VPC.\n"
        "- Una VPC es una red privada virtual.\n"
        "- Un centro de datos individual no representa una región completa.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Región = varias Availability Zones.\n"
        "Availability Zone = uno o más centros de datos.\n"
        "AWS evalúa mucho esta diferencia en Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué ventaja proporciona la facturación consolidada en AWS Organizations?",
    "opciones": [
        "Descuentos por uso agregado",
        "Más almacenamiento",
        "Más regiones",
        "Más permisos IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Descuentos por uso agregado\n\n"

        "📖 ¿Qué es la facturación consolidada?\n"
        "La facturación consolidada de AWS Organizations permite agrupar "
        "múltiples cuentas AWS bajo una única organización para simplificar "
        "la administración financiera y aprovechar beneficios compartidos.\n\n"

        "📖 Conceptos importantes:\n"
        "- Una única factura para varias cuentas.\n"
        "- Administración centralizada de costos.\n"
        "- Consolidación del uso de servicios AWS.\n"
        "- Posibilidad de obtener mayores descuentos por volumen.\n"
        "- Mantiene la separación lógica entre cuentas.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa con cuentas separadas para desarrollo, pruebas y "
        "producción puede recibir una sola factura y beneficiarse del "
        "consumo agregado de todas ellas.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- No aumenta la capacidad de almacenamiento.\n"
        "- No agrega nuevas regiones AWS.\n"
        "- No incrementa automáticamente los permisos IAM.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona múltiples cuentas y optimización de costos, "
        "la respuesta suele estar relacionada con AWS Organizations y la "
        "facturación consolidada."
    )
},

{
    "nivel": "Facil",
    "categoria": "Cloud Concepts",
    "pregunta": "¿Cuál es un beneficio principal de la agilidad en la nube?",
    "opciones": [
        "Desplegar recursos rápidamente",
        "Comprar hardware",
        "Reducir disponibilidad",
        "Aumentar tiempos de entrega"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Desplegar recursos rápidamente\n\n"

        "📖 ¿Qué significa agilidad en la nube?\n"
        "La agilidad es la capacidad de aprovisionar y desplegar recursos "
        "tecnológicos en minutos, permitiendo responder rápidamente a las "
        "necesidades del negocio.\n\n"

        "📖 Conceptos importantes:\n"
        "- Implementación rápida de recursos.\n"
        "- Menor tiempo de salida al mercado.\n"
        "- Adaptación rápida a cambios de demanda.\n"
        "- Reducción de procesos manuales.\n"
        "- Innovación más rápida.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede crear nuevos servidores, bases de datos o "
        "ambientes completos en pocos minutos sin esperar semanas para "
        "adquirir hardware físico.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- La nube reduce la necesidad de comprar hardware.\n"
        "- La disponibilidad suele aumentar, no disminuir.\n"
        "- La nube busca reducir, no aumentar, los tiempos de entrega.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Agilidad normalmente significa rapidez para desplegar recursos "
        "y adaptarse a nuevas necesidades del negocio."
    )
},

{
    "nivel": "Medio",
    "categoria": "Responsibility Model",
    "pregunta": "Según el modelo de responsabilidad compartida, ¿qué es responsabilidad de AWS?",
    "opciones": [
        "Seguridad de la infraestructura física",
        "Gestión de usuarios IAM",
        "Clasificación de datos",
        "Configuración de permisos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Seguridad de la infraestructura física\n\n"

        "📖 ¿Qué es el modelo de responsabilidad compartida?\n"
        "AWS es responsable de la seguridad de la nube, mientras que el "
        "cliente es responsable de la seguridad en la nube.\n\n"

        "📖 Responsabilidades de AWS:\n"
        "- Centros de datos físicos.\n"
        "- Hardware y servidores.\n"
        "- Redes globales.\n"
        "- Infraestructura subyacente.\n"
        "- Sistemas de energía y refrigeración.\n\n"

        "💡 Ejemplo real:\n"
        "AWS administra la seguridad física de los centros de datos donde "
        "se ejecutan los servicios utilizados por los clientes.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- La gestión de usuarios IAM corresponde al cliente.\n"
        "- La clasificación de datos es responsabilidad del cliente.\n"
        "- La configuración de permisos también es responsabilidad del cliente.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Infraestructura física, hardware y centros de datos = AWS.\n"
        "Usuarios, datos y permisos = Cliente."
    )
},

{
    "nivel": "Medio",
    "categoria": "Responsibility Model",
    "pregunta": "Según el modelo de responsabilidad compartida, ¿qué es responsabilidad del cliente?",
    "opciones": [
        "Configurar permisos IAM",
        "Operar centros de datos",
        "Administrar hardware",
        "Controlar energía eléctrica"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Configurar permisos IAM\n\n"

        "📖 ¿Qué responsabilidades tiene el cliente?\n"
        "El cliente es responsable de proteger sus datos, administrar "
        "identidades y configurar adecuadamente el acceso a los recursos AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Gestión de usuarios IAM.\n"
        "- Configuración de permisos y políticas.\n"
        "- Protección y clasificación de datos.\n"
        "- Configuración de aplicaciones.\n"
        "- Gestión de credenciales y MFA.\n\n"

        "💡 Ejemplo real:\n"
        "Un administrador debe definir quién puede acceder a un bucket S3 "
        "o lanzar una instancia EC2 mediante políticas IAM.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Los centros de datos son administrados por AWS.\n"
        "- El hardware físico es administrado por AWS.\n"
        "- La energía eléctrica y la infraestructura física son responsabilidad de AWS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Usuarios, datos, permisos y configuraciones = Cliente.\n"
        "Infraestructura física = AWS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Management",
    "pregunta": "¿Qué servicio permite etiquetar recursos para administración y control de costos?",
    "opciones": [
        "Tags",
        "Snapshots",
        "Subnets",
        "Buckets"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Tags\n\n"

        "📖 ¿Qué son las Tags?\n"
        "Las etiquetas (Tags) son pares clave-valor que permiten organizar, "
        "identificar y administrar recursos AWS de manera más eficiente.\n\n"

        "📖 Conceptos importantes:\n"
        "- Facilitan la administración de recursos.\n"
        "- Ayudan a realizar seguimiento de costos.\n"
        "- Permiten clasificar recursos por proyecto o departamento.\n"
        "- Se utilizan en reportes financieros y automatizaciones.\n\n"

        "💡 Ejemplo real:\n"
        "Una instancia EC2 puede tener etiquetas como "
        "'Proyecto=ERP' o 'Ambiente=Producción' para identificarla fácilmente.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Snapshots son copias de seguridad.\n"
        "- Subnets son segmentos de red.\n"
        "- Buckets son contenedores de almacenamiento S3.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de organización de recursos, asignación "
        "de costos o categorías administrativas, piensa en Tags."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio recopila evidencias para auditorías y cumplimiento normativo?",
    "opciones": [
        "AWS Audit Manager",
        "Athena",
        "Lambda",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Audit Manager\n\n"

        "📖 ¿Qué es AWS Audit Manager?\n"
        "AWS Audit Manager ayuda a recopilar, organizar y evaluar "
        "automáticamente evidencias necesarias para auditorías y procesos "
        "de cumplimiento normativo.\n\n"

        "📖 Conceptos importantes:\n"
        "- Automatiza la recopilación de evidencias.\n"
        "- Simplifica auditorías de cumplimiento.\n"
        "- Genera reportes y evaluaciones.\n"
        "- Reduce tareas manuales.\n"
        "- Facilita demostrar conformidad con estándares regulatorios.\n\n"

        "💡 Ejemplo real:\n"
        "Una organización puede utilizar Audit Manager para preparar "
        "evidencias relacionadas con controles de seguridad requeridos "
        "por auditores externos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Athena ejecuta consultas SQL.\n"
        "- Lambda ejecuta código sin administrar servidores.\n"
        "- SNS envía mensajes y notificaciones.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Auditoría, cumplimiento, evidencias o compliance suelen "
        "apuntar a AWS Audit Manager."
    )
},

{
    "nivel": "Facil",
    "categoria": "Billing",
    "pregunta": "¿Qué nivel de soporte AWS está incluido sin costo adicional?",
    "opciones": [
        "Basic Support",
        "Developer",
        "Business",
        "Enterprise"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Basic Support\n\n"

        "📖 ¿Qué es AWS Basic Support?\n"
        "Es el plan de soporte incluido automáticamente para todos los "
        "clientes de AWS sin costo adicional.\n\n"

        "📖 Conceptos importantes:\n"
        "- No tiene costo adicional.\n"
        "- Incluye acceso a documentación y recursos técnicos.\n"
        "- Permite administrar casos relacionados con facturación.\n"
        "- Incluye acceso a AWS Trusted Advisor con funcionalidades limitadas.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa que acaba de crear una cuenta AWS puede utilizar "
        "Basic Support sin pagar un plan de soporte adicional.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Developer es un plan pago.\n"
        "- Business es un plan pago con soporte ampliado.\n"
        "- Enterprise es el nivel más avanzado y también es pago.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si preguntan qué soporte está disponible de forma gratuita, "
        "la respuesta siempre será Basic Support."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Qué familia de instancias EC2 está diseñada para uso general?",
    "opciones": [
        "General Purpose",
        "Memory Optimized",
        "Accelerated Computing",
        "Storage Optimized"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: General Purpose\n\n"

        "📖 ¿Qué son las instancias General Purpose?\n"
        "Las instancias de propósito general están diseñadas para ofrecer "
        "un equilibrio entre CPU, memoria y capacidad de red. Son ideales "
        "para una amplia variedad de aplicaciones empresariales y cargas "
        "de trabajo comunes.\n\n"

        "📖 Conceptos importantes:\n"
        "- Balance entre CPU, memoria y red.\n"
        "- Adecuadas para aplicaciones web y empresariales.\n"
        "- Utilizadas frecuentemente en ambientes de desarrollo.\n"
        "- Incluyen familias populares como T y M.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación web corporativa con tráfico moderado puede "
        "ejecutarse eficientemente sobre una instancia General Purpose.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Memory Optimized está diseñada para aplicaciones que consumen grandes cantidades de memoria.\n"
        "- Accelerated Computing utiliza GPU o aceleradores especializados.\n"
        "- Storage Optimized está orientada a aplicaciones con alto uso de disco.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona una carga equilibrada entre CPU, RAM y red, "
        "la respuesta normalmente será General Purpose."
    )
},

{
    "nivel": "Facil",
    "categoria": "Database",
    "pregunta": "¿Qué ventaja ofrece una base de datos administrada como Amazon RDS?",
    "opciones": [
        "Backups y parches automáticos",
        "Administrar hardware manualmente",
        "Menor disponibilidad",
        "Configurar almacenamiento físico"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Backups y parches automáticos\n\n"

        "📖 ¿Qué es Amazon RDS?\n"
        "Amazon Relational Database Service (RDS) es un servicio "
        "administrado que facilita la ejecución de bases de datos "
        "relacionales en AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Backups automáticos.\n"
        "- Aplicación automática de parches.\n"
        "- Alta disponibilidad mediante Multi-AZ.\n"
        "- Escalabilidad simplificada.\n"
        "- Reducción de tareas operativas.\n\n"

        "💡 Ejemplo real:\n"
        "Un administrador puede concentrarse en la base de datos mientras "
        "AWS se encarga de respaldos, mantenimiento y actualizaciones.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- RDS elimina la necesidad de administrar hardware manualmente.\n"
        "- Está diseñado para aumentar la disponibilidad.\n"
        "- El cliente no administra infraestructura física.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de simplificar la administración de bases de "
        "datos, backups automáticos o mantenimiento administrado, "
        "la respuesta suele ser Amazon RDS."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué significa escalabilidad horizontal?",
    "opciones": [
        "Agregar más instancias",
        "Agregar más memoria a un servidor",
        "Aumentar espacio en disco",
        "Crear una nueva VPC"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Agregar más instancias\n\n"

        "📖 ¿Qué es la escalabilidad horizontal?\n"
        "La escalabilidad horizontal consiste en incrementar la capacidad "
        "de una aplicación agregando más servidores o instancias que "
        "trabajan conjuntamente para distribuir la carga.\n\n"

        "📖 Conceptos importantes:\n"
        "- También llamada Scale Out.\n"
        "- Incrementa capacidad agregando instancias.\n"
        "- Mejora disponibilidad y resiliencia.\n"
        "- Se utiliza frecuentemente junto con Auto Scaling y Load Balancers.\n\n"

        "💡 Ejemplo real:\n"
        "Si una aplicación recibe mucho tráfico, AWS Auto Scaling puede "
        "crear nuevas instancias EC2 automáticamente para soportar la carga.\n\n"

        "📖 Diferencia con escalabilidad vertical:\n"
        "- Horizontal = más servidores.\n"
        "- Vertical = más recursos en el mismo servidor.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Agregar memoria corresponde a escalabilidad vertical.\n"
        "- Aumentar almacenamiento no implica escalar horizontalmente.\n"
        "- Crear una VPC nueva no aumenta capacidad de procesamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Más instancias = Escalabilidad Horizontal."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué significa escalabilidad vertical?",
    "opciones": [
        "Aumentar CPU o RAM de una instancia",
        "Agregar más instancias",
        "Crear otra región",
        "Agregar buckets S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Aumentar CPU o RAM de una instancia\n\n"

        "📖 ¿Qué es la escalabilidad vertical?\n"
        "La escalabilidad vertical consiste en incrementar los recursos "
        "de un servidor existente agregando más CPU, memoria o capacidad "
        "de procesamiento.\n\n"

        "📖 Conceptos importantes:\n"
        "- También llamada Scale Up.\n"
        "- Mejora el rendimiento de una sola instancia.\n"
        "- Requiere cambiar a un tipo de instancia más potente.\n"
        "- Tiene límites físicos según la capacidad disponible.\n\n"

        "💡 Ejemplo real:\n"
        "Una instancia EC2 t3.medium puede migrarse a una m5.large para "
        "obtener más CPU y memoria.\n\n"

        "📖 Diferencia con escalabilidad horizontal:\n"
        "- Vertical = más CPU o RAM.\n"
        "- Horizontal = más instancias.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Agregar instancias corresponde a escalabilidad horizontal.\n"
        "- Crear una región no mejora una instancia específica.\n"
        "- S3 no participa en este concepto.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Más CPU o RAM en el mismo servidor = Escalabilidad Vertical."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio permite registrar y administrar nombres de dominio en AWS?",
    "opciones": [
        "Amazon Route 53",
        "CloudFront",
        "ELB",
        "CloudWatch"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Route 53\n\n"

        "📖 ¿Qué es Amazon Route 53?\n"
        "Route 53 es el servicio DNS administrado de AWS que permite "
        "registrar dominios y dirigir el tráfico hacia aplicaciones y "
        "recursos alojados en AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Registro de dominios.\n"
        "- Resolución DNS.\n"
        "- Enrutamiento inteligente.\n"
        "- Health Checks.\n"
        "- Alta disponibilidad global.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede registrar el dominio empresa.com y apuntarlo "
        "hacia una aplicación desplegada en AWS.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- CloudFront es una CDN.\n"
        "- ELB distribuye tráfico entre servidores.\n"
        "- CloudWatch monitorea recursos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "DNS, dominio, hostname o resolución de nombres = Route 53."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio permite administrar certificados SSL/TLS para aplicaciones AWS?",
    "opciones": [
        "AWS Certificate Manager",
        "KMS",
        "GuardDuty",
        "Inspector"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Certificate Manager (ACM)\n\n"

        "📖 ¿Qué es AWS Certificate Manager?\n"
        "AWS Certificate Manager permite aprovisionar, administrar y "
        "renovar certificados SSL/TLS para proteger aplicaciones y sitios web.\n\n"

        "📖 Conceptos importantes:\n"
        "- Emisión de certificados administrados por AWS.\n"
        "- Renovación automática.\n"
        "- Integración con Elastic Load Balancer.\n"
        "- Integración con Amazon CloudFront.\n"
        "- Facilita la implementación de HTTPS.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede proteger su aplicación web con HTTPS utilizando "
        "un certificado administrado automáticamente por ACM.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- KMS administra claves de cifrado.\n"
        "- GuardDuty detecta amenazas.\n"
        "- Inspector identifica vulnerabilidades.\n\n"

        "🎯 Tip de examen AWS:\n"
        "SSL, TLS, HTTPS o certificados digitales = AWS Certificate Manager."
    )
},

{
    "nivel": "Dificil",
    "categoria": "Cloud Concepts",
    "pregunta": "¿Cuál de las siguientes características representa una economía de escala en la nube?",
    "opciones": [
        "Costos menores debido al uso agregado de millones de clientes",
        "Compra mayor de hardware local",
        "Uso exclusivo de un centro de datos",
        "Aumento de costos operativos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Costos menores debido al uso agregado de millones de clientes\n\n"

        "📖 ¿Qué es la economía de escala en la nube?\n"
        "La economía de escala es uno de los beneficios fundamentales del "
        "cloud computing. AWS opera infraestructura para millones de clientes "
        "en todo el mundo, permitiendo distribuir costos y ofrecer servicios "
        "a precios más bajos que muchas soluciones tradicionales.\n\n"

        "📖 Conceptos importantes:\n"
        "- Los costos se distribuyen entre millones de clientes.\n"
        "- AWS compra infraestructura a gran escala.\n"
        "- Reduce costos operativos para los clientes.\n"
        "- Permite acceder a tecnología empresarial sin grandes inversiones.\n"
        "- Es un beneficio clave del modelo cloud.\n\n"

        "💡 Ejemplo real:\n"
        "Una pequeña empresa puede utilizar servidores, almacenamiento y "
        "bases de datos de nivel empresarial sin construir su propio centro "
        "de datos ni realizar grandes inversiones iniciales.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Comprar más hardware local incrementa costos.\n"
        "- Utilizar un solo centro de datos no representa economía de escala.\n"
        "- La economía de escala busca reducir costos, no aumentarlos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de reducción de costos gracias al tamaño "
        "global de AWS, la respuesta normalmente será economía de escala."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio detecta amenazas y actividades maliciosas en una cuenta AWS?",
    "opciones": [
        "Amazon GuardDuty",
        "AWS Config",
        "CloudFormation",
        "Amazon Athena"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon GuardDuty\n\n"

        "📖 ¿Qué es Amazon GuardDuty?\n"
        "Amazon GuardDuty es un servicio administrado de detección de "
        "amenazas que monitorea continuamente una cuenta AWS para "
        "identificar actividades sospechosas, comportamientos anómalos "
        "y posibles riesgos de seguridad.\n\n"

        "📖 Conceptos importantes:\n"
        "- Analiza eventos de AWS CloudTrail.\n"
        "- Monitorea consultas DNS.\n"
        "- Analiza VPC Flow Logs.\n"
        "- Utiliza machine learning e inteligencia de amenazas.\n"
        "- Genera alertas de seguridad automáticamente.\n\n"

        "💡 Ejemplo real:\n"
        "Si una credencial IAM es utilizada desde una ubicación geográfica "
        "inusual o una instancia EC2 se comunica con una dirección IP "
        "maliciosa conocida, GuardDuty puede generar una alerta.\n\n"

        "📖 Diferencias importantes:\n"
        "- GuardDuty detecta amenazas.\n"
        "- CloudTrail registra actividades.\n"
        "- Config evalúa configuraciones.\n"
        "- Security Hub centraliza hallazgos de seguridad.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- AWS Config revisa configuraciones y cumplimiento.\n"
        "- CloudFormation automatiza infraestructura.\n"
        "- Athena ejecuta consultas SQL.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Amenazas, actividad sospechosa, accesos inusuales o detección "
        "automática de riesgos = Amazon GuardDuty."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio ayuda a descubrir datos sensibles almacenados en Amazon S3?",
    "opciones": [
        "Amazon Macie",
        "GuardDuty",
        "Inspector",
        "Shield"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Macie\n\n"

        "📖 ¿Qué es Amazon Macie?\n"
        "Amazon Macie es un servicio de seguridad que utiliza machine "
        "learning para descubrir, clasificar y proteger información "
        "sensible almacenada en Amazon S3.\n\n"

        "📖 Conceptos importantes:\n"
        "- Analiza automáticamente buckets S3.\n"
        "- Detecta información personal identificable (PII).\n"
        "- Identifica números de tarjetas de crédito y datos financieros.\n"
        "- Genera hallazgos de seguridad.\n"
        "- Ayuda con auditorías y cumplimiento normativo.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede utilizar Macie para identificar si un bucket "
        "contiene datos personales de clientes o información confidencial.\n\n"

        "📖 Diferencias importantes:\n"
        "- Macie descubre datos sensibles.\n"
        "- GuardDuty detecta amenazas.\n"
        "- Inspector busca vulnerabilidades.\n"
        "- Shield protege contra ataques DDoS.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- GuardDuty detecta actividades sospechosas.\n"
        "- Inspector identifica vulnerabilidades.\n"
        "- Shield protege contra ataques DDoS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "PII, datos personales, privacidad o análisis de buckets S3 = Amazon Macie."
    )
},

{
    "nivel": "Facil",
    "categoria": "Security",
    "pregunta": "¿Qué servicio proporciona protección contra ataques DDoS?",
    "opciones": [
        "AWS Shield",
        "AWS WAF",
        "Macie",
        "CloudTrail"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Shield\n\n"

        "📖 ¿Qué es AWS Shield?\n"
        "AWS Shield es un servicio administrado que protege recursos y "
        "aplicaciones AWS contra ataques distribuidos de denegación de "
        "servicio (DDoS).\n\n"

        "📖 Conceptos importantes:\n"
        "- Protección automática contra ataques DDoS.\n"
        "- Shield Standard está incluido para todos los clientes AWS.\n"
        "- Shield Advanced proporciona protección adicional.\n"
        "- Se integra con CloudFront, Route 53 y Load Balancers.\n"
        "- Ayuda a mantener la disponibilidad de aplicaciones.\n\n"

        "💡 Ejemplo real:\n"
        "Si un atacante intenta saturar un sitio web con millones de "
        "solicitudes, AWS Shield ayuda a absorber y mitigar el ataque.\n\n"

        "📖 Diferencia con AWS WAF:\n"
        "- Shield protege contra DDoS.\n"
        "- WAF filtra solicitudes HTTP y HTTPS mediante reglas.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- AWS WAF filtra tráfico web.\n"
        "- Macie descubre datos sensibles.\n"
        "- CloudTrail registra eventos y actividades API.\n\n"

        "🎯 Tip de examen AWS:\n"
        "DDoS = AWS Shield.\n"
        "Filtrado de aplicaciones web = AWS WAF."
    )
},

{
    "nivel": "Medio",
    "categoria": "Networking",
    "pregunta": "¿Qué componente de VPC funciona como firewall a nivel de subnet?",
    "opciones": [
        "Network ACL",
        "Security Group",
        "Internet Gateway",
        "Route Table"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Network ACL\n\n"

        "📖 ¿Qué es una Network ACL?\n"
        "Una Network Access Control List (NACL) es una capa de seguridad "
        "que controla el tráfico entrante y saliente de una subnet dentro "
        "de una Amazon VPC.\n\n"

        "📖 Conceptos importantes:\n"
        "- Funciona a nivel de subnet.\n"
        "- Permite reglas Allow y Deny.\n"
        "- Es stateless (sin estado).\n"
        "- Evalúa tráfico entrante y saliente.\n"
        "- Agrega una capa adicional de protección.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede bloquear completamente un rango de direcciones "
        "IP para todas las instancias ubicadas dentro de una subnet.\n\n"

        "📖 Diferencia con Security Groups:\n"
        "- Network ACL = nivel de subnet.\n"
        "- Security Group = nivel de instancia.\n"
        "- Network ACL = stateless.\n"
        "- Security Group = stateful.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Security Group protege instancias EC2.\n"
        "- Internet Gateway proporciona salida a Internet.\n"
        "- Route Table define rutas de red.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Subnet = Network ACL.\n"
        "Instancia = Security Group.\n"
        "Una de las diferencias más preguntadas en AWS Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Storage",
    "pregunta": "¿Qué clase de almacenamiento S3 está diseñada para acceso poco frecuente pero rápido cuando se necesita?",
    "opciones": [
        "S3 Standard-IA",
        "Glacier Deep Archive",
        "EBS",
        "EFS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon S3 Standard-IA\n\n"

        "📖 ¿Qué es S3 Standard-IA?\n"
        "Amazon S3 Standard-Infrequent Access (IA) es una clase de "
        "almacenamiento diseñada para datos que se utilizan con poca "
        "frecuencia, pero que deben estar disponibles inmediatamente "
        "cuando se necesiten.\n\n"

        "📖 Conceptos importantes:\n"
        "- IA significa Infrequent Access.\n"
        "- Menor costo de almacenamiento que S3 Standard.\n"
        "- Recuperación inmediata en milisegundos.\n"
        "- Alta durabilidad y disponibilidad.\n"
        "- Ideal para respaldos y recuperación ante desastres.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede almacenar copias de seguridad mensuales que "
        "rara vez consulta, pero que necesita recuperar rápidamente en "
        "caso de una emergencia.\n\n"

        "📖 Diferencia con Glacier:\n"
        "- Standard-IA permite acceso inmediato.\n"
        "- Glacier está orientado al archivado.\n"
        "- Glacier puede requerir tiempos de recuperación mayores.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Glacier Deep Archive está diseñado para archivado a muy largo plazo.\n"
        "- EBS es almacenamiento en bloques para EC2.\n"
        "- EFS es almacenamiento compartido basado en archivos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Poco acceso + recuperación rápida = S3 Standard-IA.\n"
        "Archivado a muy largo plazo + costo mínimo = Glacier."
    )
},

{
    "nivel": "Facil",
    "categoria": "Global Infrastructure",
    "pregunta": "¿Qué es una Región AWS?",
    "opciones": [
        "Ubicación geográfica que contiene varias Availability Zones",
        "Una subnet",
        "Una VPC",
        "Un centro de datos individual"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Ubicación geográfica que contiene varias Availability Zones\n\n"

        "📖 ¿Qué es una Región AWS?\n"
        "Una Región AWS es una ubicación geográfica independiente donde "
        "AWS opera infraestructura física para ofrecer sus servicios cloud. "
        "Cada región está compuesta por múltiples Availability Zones "
        "(AZ) conectadas mediante redes de alta velocidad.\n\n"

        "📖 Conceptos importantes:\n"
        "- Una región contiene varias Availability Zones.\n"
        "- Las regiones están aisladas entre sí.\n"
        "- Permiten desplegar recursos cerca de los usuarios.\n"
        "- Ayudan a reducir la latencia.\n"
        "- Son fundamentales para la resiliencia y recuperación ante desastres.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa latinoamericana puede implementar su aplicación en "
        "la región South America (São Paulo) para ofrecer una mejor "
        "experiencia a sus usuarios.\n\n"

        "📖 Diferencia importante:\n"
        "- Región = área geográfica completa.\n"
        "- Availability Zone = uno o más centros de datos dentro de una región.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Una subnet es una división lógica de una VPC.\n"
        "- Una VPC es una red privada virtual.\n"
        "- Un centro de datos individual no representa una región completa.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Región = varias Availability Zones.\n"
        "Availability Zone = uno o más centros de datos.\n"
        "Esta diferencia aparece frecuentemente en el examen Practitioner."
    )
},

{
    "nivel": "Medio",
    "categoria": "Billing",
    "pregunta": "¿Qué ventaja proporciona la facturación consolidada en AWS Organizations?",
    "opciones": [
        "Descuentos por uso agregado",
        "Más almacenamiento",
        "Más regiones",
        "Más permisos IAM"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Descuentos por uso agregado\n\n"

        "📖 ¿Qué es la facturación consolidada?\n"
        "AWS Organizations permite administrar múltiples cuentas AWS "
        "desde una organización centralizada y recibir una única factura "
        "consolidada para todas ellas.\n\n"

        "📖 Conceptos importantes:\n"
        "- Una sola factura para múltiples cuentas.\n"
        "- Administración simplificada de costos.\n"
        "- Uso agregado entre cuentas.\n"
        "- Acceso a beneficios y descuentos acumulados.\n"
        "- Mejor visibilidad financiera de la organización.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede tener cuentas separadas para producción, "
        "desarrollo y pruebas, pero mantener una única factura y "
        "aprovechar el consumo acumulado.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- No incrementa el almacenamiento disponible.\n"
        "- No agrega nuevas regiones AWS.\n"
        "- No otorga más permisos IAM automáticamente.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Múltiples cuentas + ahorro de costos + una sola factura = "
        "AWS Organizations con facturación consolidada."
    )
},

{
    "nivel": "Facil",
    "categoria": "Cloud Concepts",
    "pregunta": "¿Cuál es un beneficio principal de la agilidad en la nube?",
    "opciones": [
        "Desplegar recursos rápidamente",
        "Comprar hardware",
        "Reducir disponibilidad",
        "Aumentar tiempos de entrega"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Desplegar recursos rápidamente\n\n"

        "📖 ¿Qué significa agilidad en la nube?\n"
        "La agilidad es la capacidad de aprovisionar recursos e "
        "implementar soluciones rápidamente, permitiendo responder "
        "con mayor velocidad a las necesidades del negocio.\n\n"

        "📖 Conceptos importantes:\n"
        "- Creación rápida de recursos.\n"
        "- Menor tiempo de salida al mercado.\n"
        "- Mayor capacidad de innovación.\n"
        "- Adaptación rápida a cambios de demanda.\n"
        "- Menos dependencia de procesos manuales.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede implementar nuevos servidores, bases de datos "
        "o aplicaciones en minutos, en lugar de esperar semanas por "
        "equipos físicos.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- La nube reduce la necesidad de comprar hardware.\n"
        "- No busca reducir disponibilidad.\n"
        "- Busca disminuir los tiempos de entrega, no aumentarlos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Agilidad suele asociarse con velocidad, innovación y "
        "aprovisionamiento rápido de recursos."
    )
},

{
    "nivel": "Medio",
    "categoria": "Responsibility Model",
    "pregunta": "Según el modelo de responsabilidad compartida, ¿qué es responsabilidad de AWS?",
    "opciones": [
        "Seguridad de la infraestructura física",
        "Gestión de usuarios IAM",
        "Clasificación de datos",
        "Configuración de permisos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Seguridad de la infraestructura física\n\n"

        "📖 ¿Qué es el modelo de responsabilidad compartida?\n"
        "AWS es responsable de la seguridad de la nube, mientras que "
        "el cliente es responsable de la seguridad dentro de la nube.\n\n"

        "📖 Responsabilidades de AWS:\n"
        "- Centros de datos físicos.\n"
        "- Hardware y servidores.\n"
        "- Redes físicas.\n"
        "- Infraestructura global.\n"
        "- Sistemas de energía y refrigeración.\n\n"

        "💡 Ejemplo real:\n"
        "AWS controla el acceso físico a los centros de datos y protege "
        "el hardware donde se ejecutan los servicios utilizados por los clientes.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- La gestión de usuarios IAM es responsabilidad del cliente.\n"
        "- La clasificación de datos es responsabilidad del cliente.\n"
        "- La configuración de permisos corresponde al cliente.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Infraestructura física, hardware y centros de datos = AWS.\n"
        "Usuarios, datos y configuraciones = Cliente."
    )
},

{
    "nivel": "Medio",
    "categoria": "Responsibility Model",
    "pregunta": "Según el modelo de responsabilidad compartida, ¿qué es responsabilidad del cliente?",
    "opciones": [
        "Configurar permisos IAM",
        "Operar centros de datos",
        "Administrar hardware",
        "Controlar energía eléctrica"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Configurar permisos IAM\n\n"

        "📖 ¿Qué responsabilidades tiene el cliente?\n"
        "Los clientes son responsables de administrar el acceso a sus "
        "recursos y proteger la información que almacenan en AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Gestión de usuarios IAM.\n"
        "- Configuración de permisos y políticas.\n"
        "- Protección y clasificación de datos.\n"
        "- Configuración de aplicaciones.\n"
        "- Implementación de MFA y controles de acceso.\n\n"

        "💡 Ejemplo real:\n"
        "Un administrador AWS debe decidir qué usuarios pueden acceder "
        "a un bucket S3 o administrar instancias EC2 mediante IAM.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Los centros de datos son administrados por AWS.\n"
        "- El hardware físico es administrado por AWS.\n"
        "- La energía eléctrica es responsabilidad de AWS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Usuarios, permisos y datos = Cliente.\n"
        "Infraestructura física = AWS."
    )
},

{
    "nivel": "Facil",
    "categoria": "Management",
    "pregunta": "¿Qué servicio permite etiquetar recursos para administración y control de costos?",
    "opciones": [
        "Tags",
        "Snapshots",
        "Subnets",
        "Buckets"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Tags\n\n"

        "📖 ¿Qué son las Tags?\n"
        "Las etiquetas (Tags) son pares clave-valor utilizados para "
        "identificar, organizar y administrar recursos AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Facilitan la organización de recursos.\n"
        "- Ayudan a controlar y asignar costos.\n"
        "- Permiten automatizaciones basadas en etiquetas.\n"
        "- Mejoran la gobernanza y administración.\n"
        "- Son ampliamente utilizadas en ambientes empresariales.\n\n"

        "💡 Ejemplo real:\n"
        "Una instancia EC2 puede tener etiquetas como "
        "'Proyecto=ERP', 'Ambiente=Producción' o "
        "'Departamento=Finanzas'.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Snapshots son copias de seguridad.\n"
        "- Subnets son segmentos de red.\n"
        "- Buckets son contenedores de almacenamiento S3.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Organización de recursos, reportes de costos o clasificación "
        "administrativa = Tags."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio recopila evidencias para auditorías y cumplimiento normativo?",
    "opciones": [
        "AWS Audit Manager",
        "Athena",
        "Lambda",
        "SNS"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Audit Manager\n\n"

        "📖 ¿Qué es AWS Audit Manager?\n"
        "AWS Audit Manager ayuda a recopilar, organizar y evaluar "
        "automáticamente evidencias para auditorías y procesos de "
        "cumplimiento normativo.\n\n"

        "📖 Conceptos importantes:\n"
        "- Automatiza la recopilación de evidencias.\n"
        "- Reduce el trabajo manual de auditoría.\n"
        "- Facilita procesos de cumplimiento.\n"
        "- Genera informes y evaluaciones.\n"
        "- Ayuda a demostrar conformidad con estándares regulatorios.\n\n"

        "💡 Ejemplo real:\n"
        "Una organización que debe cumplir normativas de seguridad puede "
        "utilizar Audit Manager para recopilar evidencias necesarias para auditorías.\n\n"

        "📖 Diferencia con otros servicios:\n"
        "- Audit Manager recopila evidencias.\n"
        "- CloudTrail registra actividades.\n"
        "- Config evalúa configuraciones.\n"
        "- GuardDuty detecta amenazas.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Athena ejecuta consultas SQL.\n"
        "- Lambda ejecuta código serverless.\n"
        "- SNS envía mensajes y notificaciones.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Auditorías, cumplimiento, compliance o evidencias = AWS Audit Manager."
    )
},

{
    "nivel": "Facil",
    "categoria": "Billing",
    "pregunta": "¿Qué nivel de soporte AWS está incluido sin costo adicional?",
    "opciones": [
        "Basic Support",
        "Developer",
        "Business",
        "Enterprise"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Basic Support\n\n"

        "📖 ¿Qué es AWS Basic Support?\n"
        "AWS Basic Support es el plan de soporte incluido automáticamente "
        "para todos los clientes de AWS sin costo adicional. Proporciona "
        "acceso a recursos esenciales para comenzar a utilizar la nube.\n\n"

        "📖 Conceptos importantes:\n"
        "- Incluido gratuitamente con cualquier cuenta AWS.\n"
        "- Acceso a documentación técnica y whitepapers.\n"
        "- Acceso al AWS Health Dashboard.\n"
        "- Gestión de casos relacionados con facturación.\n"
        "- Acceso limitado a AWS Trusted Advisor.\n\n"

        "💡 Ejemplo real:\n"
        "Una startup que acaba de crear su cuenta AWS puede utilizar "
        "Basic Support para consultar documentación oficial y resolver "
        "inquietudes de facturación sin adquirir un plan adicional.\n\n"

        "📖 Otros planes de soporte:\n"
        "- Developer: soporte técnico para entornos de desarrollo.\n"
        "- Business: soporte para cargas de trabajo productivas.\n"
        "- Enterprise: soporte avanzado para organizaciones críticas.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Developer es un plan de soporte pago.\n"
        "- Business es un plan pago orientado a producción.\n"
        "- Enterprise es el plan más avanzado y también es de pago.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si preguntan cuál es el único plan de soporte gratuito, "
        "la respuesta siempre será Basic Support."
    )
},

{
    "nivel": "Medio",
    "categoria": "Compute",
    "pregunta": "¿Qué familia de instancias EC2 está diseñada para uso general?",
    "opciones": [
        "General Purpose",
        "Memory Optimized",
        "Accelerated Computing",
        "Storage Optimized"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: General Purpose\n\n"

        "📖 ¿Qué son las instancias General Purpose?\n"
        "Las instancias General Purpose ofrecen un equilibrio entre "
        "CPU, memoria y red. Están diseñadas para ejecutar una gran "
        "variedad de aplicaciones empresariales y cargas de trabajo comunes.\n\n"

        "📖 Conceptos importantes:\n"
        "- Balance entre procesamiento, memoria y red.\n"
        "- Adecuadas para aplicaciones web.\n"
        "- Ideales para entornos empresariales generales.\n"
        "- Son una de las familias EC2 más utilizadas.\n"
        "- Incluyen familias como T y M.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación web corporativa con tráfico moderado puede "
        "ejecutarse perfectamente en una instancia de propósito general.\n\n"

        "📖 Otras familias EC2:\n"
        "- Memory Optimized: grandes cantidades de RAM.\n"
        "- Compute Optimized: alto rendimiento de CPU.\n"
        "- Storage Optimized: alto rendimiento de disco.\n"
        "- Accelerated Computing: GPU y aceleradores especializados.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Memory Optimized prioriza la memoria.\n"
        "- Accelerated Computing está orientada a GPU y ML.\n"
        "- Storage Optimized está diseñada para alto rendimiento de almacenamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta habla de una carga equilibrada entre CPU, memoria y red, "
        "la respuesta normalmente será General Purpose."
    )
},

{
    "nivel": "Facil",
    "categoria": "Database",
    "pregunta": "¿Qué ventaja ofrece una base de datos administrada como Amazon RDS?",
    "opciones": [
        "Backups y parches automáticos",
        "Administrar hardware manualmente",
        "Menor disponibilidad",
        "Configurar almacenamiento físico"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Backups y parches automáticos\n\n"

        "📖 ¿Qué es Amazon RDS?\n"
        "Amazon Relational Database Service (RDS) es un servicio "
        "administrado que facilita la implementación, operación y "
        "escalabilidad de bases de datos relacionales en AWS.\n\n"

        "📖 Conceptos importantes:\n"
        "- Backups automáticos.\n"
        "- Aplicación automática de parches.\n"
        "- Alta disponibilidad mediante Multi-AZ.\n"
        "- Monitoreo integrado.\n"
        "- Escalabilidad simplificada.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede utilizar Amazon RDS para ejecutar una base "
        "de datos MySQL mientras AWS se encarga de respaldos, actualizaciones "
        "y tareas de mantenimiento.\n\n"

        "📖 Motores compatibles:\n"
        "- MySQL.\n"
        "- PostgreSQL.\n"
        "- MariaDB.\n"
        "- Oracle.\n"
        "- Microsoft SQL Server.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- RDS elimina la necesidad de administrar hardware.\n"
        "- Está diseñado para aumentar la disponibilidad.\n"
        "- La infraestructura física es responsabilidad de AWS.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Backups automáticos, parches administrados y reducción de tareas "
        "operativas suelen indicar Amazon RDS."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué significa escalabilidad horizontal?",
    "opciones": [
        "Agregar más instancias",
        "Agregar más memoria a un servidor",
        "Aumentar espacio en disco",
        "Crear una nueva VPC"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Agregar más instancias\n\n"

        "📖 ¿Qué es la escalabilidad horizontal?\n"
        "La escalabilidad horizontal consiste en aumentar la capacidad "
        "de una aplicación agregando más servidores o instancias para "
        "distribuir la carga de trabajo.\n\n"

        "📖 Conceptos importantes:\n"
        "- También se conoce como Scale Out.\n"
        "- Incrementa capacidad agregando instancias.\n"
        "- Mejora disponibilidad y resiliencia.\n"
        "- Funciona junto con Elastic Load Balancing.\n"
        "- Frecuentemente se implementa mediante Auto Scaling.\n\n"

        "💡 Ejemplo real:\n"
        "Una aplicación pasa de 2 a 10 instancias EC2 cuando aumenta "
        "el tráfico de usuarios.\n\n"

        "📖 Relación con Auto Scaling:\n"
        "AWS Auto Scaling normalmente implementa escalabilidad horizontal "
        "lanzando o eliminando instancias automáticamente según la demanda.\n\n"

        "📖 Diferencia con escalabilidad vertical:\n"
        "- Horizontal = más instancias.\n"
        "- Vertical = más CPU o RAM.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Agregar memoria corresponde a escalabilidad vertical.\n"
        "- Aumentar disco no define escalabilidad horizontal.\n"
        "- Crear una VPC no aumenta la potencia de procesamiento.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Más servidores o más instancias = Escalabilidad Horizontal."
    )
},

{
    "nivel": "Medio",
    "categoria": "Architecture",
    "pregunta": "¿Qué significa escalabilidad vertical?",
    "opciones": [
        "Aumentar CPU o RAM de una instancia",
        "Agregar más instancias",
        "Crear otra región",
        "Agregar buckets S3"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Aumentar CPU o RAM de una instancia\n\n"

        "📖 ¿Qué es la escalabilidad vertical?\n"
        "La escalabilidad vertical consiste en aumentar los recursos "
        "de un servidor existente agregando más CPU, RAM o potencia "
        "de procesamiento.\n\n"

        "📖 Conceptos importantes:\n"
        "- También se conoce como Scale Up.\n"
        "- Incrementa recursos de una sola instancia.\n"
        "- Suele requerir cambiar de tipo de instancia.\n"
        "- Es fácil de implementar.\n"
        "- Tiene límites físicos de crecimiento.\n\n"

        "💡 Ejemplo real:\n"
        "Una instancia EC2 t3.medium puede convertirse en una m5.2xlarge "
        "para obtener más CPU y memoria.\n\n"

        "📖 Diferencia con escalabilidad horizontal:\n"
        "- Vertical = más CPU y RAM.\n"
        "- Horizontal = más instancias.\n\n"

        "📖 Limitación importante:\n"
        "La escalabilidad vertical tiene un límite porque existe un "
        "tamaño máximo disponible para cada familia de instancias EC2.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Agregar instancias corresponde a escalabilidad horizontal.\n"
        "- Crear regiones no incrementa recursos de una instancia.\n"
        "- Los buckets S3 no participan en este tipo de escalado.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Más CPU o más RAM en el mismo servidor = Escalabilidad Vertical."
    )
},

{
    "nivel": "Facil",
    "categoria": "Networking",
    "pregunta": "¿Qué servicio permite registrar y administrar nombres de dominio en AWS?",
    "opciones": [
        "Amazon Route 53",
        "CloudFront",
        "ELB",
        "CloudWatch"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Amazon Route 53\n\n"

        "📖 ¿Qué es Amazon Route 53?\n"
        "Route 53 es el servicio DNS administrado de AWS que permite "
        "registrar dominios, administrar registros DNS y dirigir "
        "tráfico hacia aplicaciones y recursos.\n\n"

        "📖 Conceptos importantes:\n"
        "- Registro de dominios.\n"
        "- DNS administrado.\n"
        "- Health Checks.\n"
        "- Routing basado en latencia.\n"
        "- Routing basado en geolocalización.\n"
        "- Failover automático.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa registra el dominio empresa.com y utiliza Route 53 "
        "para dirigir usuarios hacia una aplicación desplegada en AWS.\n\n"

        "📖 Uso frecuente en AWS:\n"
        "- Resolver nombres de dominio.\n"
        "- Distribuir tráfico global.\n"
        "- Detectar recursos no disponibles.\n"
        "- Implementar estrategias de alta disponibilidad.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- CloudFront es una CDN.\n"
        "- ELB distribuye tráfico entre servidores.\n"
        "- CloudWatch monitorea recursos y aplicaciones.\n\n"

        "🎯 Tip de examen AWS:\n"
        "DNS, dominios, hostname, resolución de nombres o routing DNS = Route 53."
    )
},

{
    "nivel": "Medio",
    "categoria": "Security",
    "pregunta": "¿Qué servicio permite administrar certificados SSL/TLS para aplicaciones AWS?",
    "opciones": [
        "AWS Certificate Manager",
        "KMS",
        "GuardDuty",
        "Inspector"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: AWS Certificate Manager (ACM)\n\n"

        "📖 ¿Qué es AWS Certificate Manager?\n"
        "AWS Certificate Manager (ACM) permite aprovisionar, administrar "
        "y renovar certificados SSL/TLS utilizados para proteger "
        "sitios web, APIs y aplicaciones.\n\n"

        "📖 Conceptos importantes:\n"
        "- Emisión de certificados administrados por AWS.\n"
        "- Renovación automática.\n"
        "- Integración con Application Load Balancer.\n"
        "- Integración con CloudFront.\n"
        "- Facilita la implementación de HTTPS.\n"
        "- Reduce tareas administrativas relacionadas con certificados.\n\n"

        "💡 Ejemplo real:\n"
        "Una empresa puede proteger una aplicación web con HTTPS "
        "utilizando un certificado administrado automáticamente por ACM.\n\n"

        "📖 Diferencia con otros servicios:\n"
        "- ACM administra certificados SSL/TLS.\n"
        "- KMS administra claves de cifrado.\n"
        "- GuardDuty detecta amenazas.\n"
        "- Inspector detecta vulnerabilidades.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- KMS administra claves criptográficas y cifrado.\n"
        "- GuardDuty se utiliza para detección de amenazas.\n"
        "- Inspector evalúa vulnerabilidades de seguridad.\n\n"

        "🎯 Tip de examen AWS:\n"
        "SSL, TLS, HTTPS o certificados digitales = AWS Certificate Manager.\n"
        "Claves de cifrado = AWS KMS."
    )
},
{
    "nivel": "Dificil",
    "categoria": "Cloud Concepts",
    "pregunta": "¿Cuál de las siguientes características representa una economía de escala en la nube?",
    "opciones": [
        "Costos menores debido al uso agregado de millones de clientes",
        "Compra mayor de hardware local",
        "Uso exclusivo de un centro de datos",
        "Aumento de costos operativos"
    ],
    "correcta": 0,
    "explicacion": (
        "✅ Respuesta correcta: Costos menores debido al uso agregado de millones de clientes\n\n"

        "📖 ¿Qué es la economía de escala en la nube?\n"
        "La economía de escala es uno de los beneficios fundamentales del "
        "cloud computing. AWS presta servicios a millones de clientes en "
        "todo el mundo, lo que le permite distribuir costos operativos e "
        "infraestructura entre una enorme base de usuarios.\n\n"

        "📖 Conceptos importantes:\n"
        "- AWS opera infraestructura a escala global.\n"
        "- Los costos se distribuyen entre millones de clientes.\n"
        "- Se reducen costos de adquisición y operación de hardware.\n"
        "- Los clientes pagan solo por los recursos que utilizan.\n"
        "- Permite acceder a tecnología empresarial sin grandes inversiones iniciales.\n\n"

        "💡 Ejemplo real:\n"
        "Una pequeña empresa puede ejecutar aplicaciones en la misma "
        "infraestructura utilizada por grandes corporaciones sin tener "
        "que construir ni mantener un centro de datos propio.\n\n"

        "📖 ¿Por qué es importante?\n"
        "Gracias a la economía de escala, AWS puede ofrecer servicios "
        "más económicos, innovar rápidamente y trasladar parte de esos "
        "ahorros a los clientes mediante reducciones de precios y modelos "
        "de pago por uso.\n\n"

        "❌ Por qué las otras respuestas son incorrectas:\n"
        "- Comprar más hardware local generalmente aumenta los costos.\n"
        "- Utilizar un único centro de datos no representa economía de escala.\n"
        "- La economía de escala busca reducir costos operativos, no aumentarlos.\n\n"

        "🎯 Tip de examen AWS:\n"
        "Si la pregunta menciona reducción de costos gracias al uso "
        "compartido de infraestructura por millones de clientes, "
        "la respuesta normalmente será economía de escala."
    )
},

]


#gamesito

preguntas_juego = []
indice_actual = 0
correctas = 0
incorrectas = 0

def game():

    # Verificar si ya está abierta
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "AWS Certification Game":
            ventana.lift()
            ventana.focus_force()
            return

    # Posición al lado de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()

    ventana_game = ctk.CTkToplevel(root)
    ventana_game.title("AWS Certification Game")
    ventana_game.geometry(f"235x450+{x + ancho_principal}+{y}")
    ventana_game.configure(fg_color="#1E1E1E")

    # Fuerza que aparezca al frente
    ventana_game.lift()
    ventana_game.focus_force()
    ventana_game.attributes("-topmost", True)

    # Quita el topmost después de mostrarse
    ventana_game.after(
        100,
        lambda: ventana_game.attributes("-topmost", False)
    )

    ventanas_hijas.append(ventana_game)

    titulo = ctk.CTkLabel(
        ventana_game,
        text="AWS Certification Practice",
        font=("Arial", 15, "bold")
    )
    titulo.pack(pady=(15, 20))

    certificaciones = [
        "Cloud Practitioner",
        "Solutions Architect",
        "SysOps Administrator",
        "Developer",
        "Machine Learning",
        "Cloud Practitioner AI"
    ]

    for cert in certificaciones:

        if cert == "Cloud Practitioner":
        
            def comando():
                ventana_game.destroy()
                entrenamiento_cloud()

        else:
            comando = lambda c=cert: print(f"Seleccionado: {c}")

        btn = ctk.CTkButton(
            ventana_game,
            text=cert,
            width=170,
            height=38,
            corner_radius=10,
            font=("Arial", 12, "bold"),
            command=comando
        )

        btn.pack(pady=6)
        
        
def entrenamiento_cloud():

    global ventana_entrenamiento

    if ventana_entrenamiento is not None:

        if ventana_entrenamiento.winfo_exists():

            ventana_entrenamiento.lift()
            ventana_entrenamiento.focus_force()

            return
        
    def cerrar_entrenamiento():

        global ventana_entrenamiento

        ventana.destroy()

        ventana_entrenamiento = None


    preguntas_faciles = [
        p for p in preguntas_cloud_practitioner
        if p["nivel"] == "Facil"
    ]

    preguntas_medias = [
        p for p in preguntas_cloud_practitioner
        if p["nivel"] == "Medio"
    ]

    preguntas_dificiles = [
        p for p in preguntas_cloud_practitioner
        if p["nivel"] == "Dificil"
    ]

    preguntas_juego = (
        random.sample(
            preguntas_faciles,
            min(5, len(preguntas_faciles))
        )
        +
        random.sample(
            preguntas_medias,
            min(7, len(preguntas_medias))
        )
        +
        random.sample(
            preguntas_dificiles,
            min(8, len(preguntas_dificiles))
        )
    )

    random.shuffle(preguntas_juego)



    indice_actual = 0
    correctas = 0
    incorrectas = 0
    ventana_resumen = None

    respuestas_usuario = [None] * len(preguntas_juego)

    ventana_entrenamiento = ctk.CTkToplevel(root)

    ventana = ventana_entrenamiento
    ventana.title("Cloud Practitioner Training")
    ventana.geometry("780x620")
    ventana.minsize(780, 620)

    titulo = ctk.CTkLabel(
        ventana,
        text="AWS Cloud Practitioner",
        font=("Arial", 18, "bold")
    )
    titulo.pack(pady=10)

    lbl_contador = ctk.CTkLabel(
        ventana,
        text="",
        font=("Arial", 13)
    )
    lbl_contador.pack()
    
    lbl_estadisticas = ctk.CTkLabel(
        ventana,
        text="✅ 0 | ❌ 0 | ❓ 0",
        font=("Arial", 13)
    )

    lbl_estadisticas.pack(pady=5)

    lbl_pregunta = ctk.CTkLabel(
        ventana,
        text="",
        wraplength=800,
        font=("Arial", 15, "bold")
    )
    lbl_pregunta.pack(pady=20)

    frame_opciones = ctk.CTkFrame(ventana)
    
    frame_opciones.pack(
        fill="x",
        expand=True,
        padx=20,
        pady=10
    )
    
    # ==========================
    # ÁREA DE EXPLICACIÓN CON SCROLL
    # ==========================
    
    frame_resultado = ctk.CTkScrollableFrame(
        master=ventana,
        height=120
    )

    frame_resultado.pack(
        fill="x",
        expand=False,
        padx=10,
        pady=(15, 5)
    )

    lbl_estado = ctk.CTkLabel(
        frame_resultado,
        text="",
        font=("Arial", 15, "bold")
    )
    lbl_estado.pack(pady=5)
    
    lbl_resultado = ctk.CTkLabel(
        frame_resultado,
        text="",
        wraplength=800,
        justify="left",
        anchor="w",
        font=("Arial", 13)
    )
    
    lbl_resultado.pack(
        fill="x",
        padx=10,
        pady=10
    )
    
    def actualizar_wrap(event):

        if event.widget != ventana:
            return

        ancho = max(700, event.width - 120)

        lbl_pregunta.configure(
            wraplength=ancho
        )

        lbl_resultado.configure(
            wraplength=ancho
        )

    ventana.bind(
        "<Configure>",
        actualizar_wrap
    )

    botones = []

    def actualizar_estadisticas():

        pendientes = respuestas_usuario.count(None)

        lbl_estadisticas.configure(
            text=
            f"✅ {correctas}   "
            f"❌ {incorrectas}   "
            f"❓ {pendientes}"
        )

    frame_nav = ctk.CTkFrame(
        ventana,
        fg_color="transparent"
    )
    frame_nav.pack(
        pady=(5, 15)
    )
    

    def mostrar_reporte_en_pantalla():

        for widget in frame_resultado.winfo_children():
            widget.destroy()

        porcentaje = round(
            (correctas / len(preguntas_juego)) * 100
        )

        resultado_final = (
            "✅ APROBADO"
            if porcentaje >= 70
            else "❌ NO APROBADO"
        )

        ctk.CTkLabel(
            frame_resultado,
            text=resultado_final,
            font=("Arial", 20, "bold"),
            text_color=(
                "lightgreen"
                if porcentaje >= 70
                else "red"
            )
        ).pack(pady=10)

        ctk.CTkLabel(
            frame_resultado,
            text=(
                f"✅ Correctas: {correctas}\n"
                f"❌ Incorrectas: {incorrectas}\n"
                f"📊 Porcentaje: {porcentaje}%"
            ),
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        for i, pregunta in enumerate(preguntas_juego):

            respuesta_usuario = respuestas_usuario[i]

            correcta = pregunta["correcta"]

            acerto = respuesta_usuario == correcta

            estado = (
                "✅ CORRECTA"
                if acerto
                else "❌ INCORRECTA"
            )

            color = (
                "lightgreen"
                if acerto
                else "#ff6666"
            )

            respuesta_texto = (
                pregunta["opciones"][respuesta_usuario]
                if respuesta_usuario is not None
                else "No respondida"
            )

            # Título de la pregunta
            ctk.CTkLabel(
                frame_resultado,
                text=f"Pregunta {i+1}",
                font=("Arial", 15, "bold"),
                text_color="white"
            ).pack(
                anchor="w",
                padx=10,
                pady=(10, 0)
            )

            # Estado en color
            ctk.CTkLabel(
                frame_resultado,
                text=estado,
                font=("Arial", 15, "bold"),
                text_color=color
            ).pack(
                anchor="w",
                padx=10,
                pady=(0, 10)
            )

            # Resto de la información en blanco
            texto = f"""
    Nivel:
    {pregunta['nivel']}

    Categoría:
    {pregunta['categoria']}

    Pregunta:
    {pregunta['pregunta']}

    Tu respuesta:
    {respuesta_texto}

    Respuesta correcta:
    {pregunta['opciones'][correcta]}

    Explicación:
    {pregunta['explicacion']}
    """

            ctk.CTkLabel(
                frame_resultado,
                text=texto,
                wraplength=950,
                justify="left",
                anchor="w",
                text_color="white",
                font=("Arial", 13)
            ).pack(
                fill="x",
                padx=10,
                pady=5
            )

            ctk.CTkFrame(
                frame_resultado,
                height=2
            ).pack(
                fill="x",
                padx=5,
                pady=5
            )

    def mostrar_pregunta():
    
        pregunta = preguntas_juego[indice_actual]
    
        lbl_contador.configure(
            text=
            f"Pregunta {indice_actual + 1} de {len(preguntas_juego)} | "
            f"{pregunta['nivel']} | "
            f"{pregunta['categoria']}"
        )
    
        lbl_pregunta.configure(
            text=pregunta["pregunta"]
        )
    
        respuesta_usuario = respuestas_usuario[indice_actual]

        for i in range(4):
        
            botones[i].configure(
                text=pregunta["opciones"][i],
                fg_color=["#3B8ED0", "#1F6AA5"],  # color original CTk
                state="normal"
            )

        if respuesta_usuario is None:
        
            for boton in botones:
                boton.configure(state="normal")

        else:
        
            correcta = pregunta["correcta"]

            for boton in botones:
                boton.configure(state="disabled")

            # Respuesta correcta en verde
            botones[correcta].configure(
                fg_color="green"
            )

            # Si respondió mal, marcar su respuesta en rojo
            if respuesta_usuario != correcta:
            
                botones[respuesta_usuario].configure(
                    fg_color="red"
                )

        lbl_estado.configure(text="")
        lbl_resultado.configure(text="")

        if respuesta_usuario is not None:

            correcta = pregunta["correcta"]

            if respuesta_usuario == correcta:
            
                lbl_estado.configure(
                    text="✅ Correcto",
                    text_color="lightgreen"
                )

                lbl_resultado.configure(
                    text=
                    f"Tu respuesta: {pregunta['opciones'][respuesta_usuario]}\n\n"
                    f"{pregunta['explicacion']}",
                    text_color="white"
                )

            else:

                lbl_estado.configure(
                    text="❌ Incorrecto",
                    text_color="red"
                )

                lbl_resultado.configure(
                    text=
                    f"Tu respuesta: {pregunta['opciones'][respuesta_usuario]}\n\n"
                    f"Respuesta correcta: {pregunta['opciones'][correcta]}\n\n"
                    f"{pregunta['explicacion']}",
                    text_color="white"
                )
    
        try:
            frame_resultado._parent_canvas.yview_moveto(0)
        except Exception:
            pass
    
    def validar(respuesta):

        nonlocal correctas
        nonlocal incorrectas

        pregunta = preguntas_juego[indice_actual]

        if respuestas_usuario[indice_actual] is not None:
            return

        respuestas_usuario[indice_actual] = respuesta

        correcta = pregunta["correcta"]

        for boton in botones:
            boton.configure(state="disabled")

        if respuesta == correcta:

            correctas += 1

            actualizar_estadisticas()

            botones[correcta].configure(
                fg_color="green"
            )

            lbl_estado.configure(
                text="✅ Correcto",
                text_color="lightgreen"
            )

            lbl_resultado.configure(
                text=pregunta['explicacion'],
                text_color="white"
            )

        else:

            incorrectas += 1

            actualizar_estadisticas()

            botones[correcta].configure(
                fg_color="green"
            )

            botones[respuesta].configure(
                fg_color="red"
            )

            lbl_estado.configure(
                text="❌ Incorrecto",
                text_color="red"
            )

            lbl_resultado.configure(
                text=
                f"Tu respuesta: {pregunta['opciones'][respuesta]}\n\n"
                f"Respuesta correcta: {pregunta['opciones'][correcta]}\n\n"
                f"{pregunta['explicacion']}",
                text_color="white"
            )

    def mostrar_resumen():

        nonlocal ventana_resumen

        # Si ya existe una ventana resumen la trae al frente
        if ventana_resumen is not None:

            if ventana_resumen.winfo_exists():

                ventana_resumen.lift()
                ventana_resumen.focus_force()

                return

        ventana_resumen = ctk.CTkToplevel(ventana)

        resumen = ventana_resumen

        resumen.title("Resumen del Examen")
        resumen.geometry("500x600")

        resumen.transient(ventana)
        resumen.lift()
        resumen.focus_force()

        resumen.attributes("-topmost", True)

        resumen.after(
            200,
            lambda: resumen.attributes("-topmost", False)
        )

        def cerrar_resumen():

            nonlocal ventana_resumen

            ventana_resumen.destroy()
            ventana_resumen = None

        resumen.protocol(
            "WM_DELETE_WINDOW",
            cerrar_resumen
        )

        frame = ctk.CTkScrollableFrame(
            resumen
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        respondidas = sum(
            1 for r in respuestas_usuario
            if r is not None
        )

        pendientes = len(respuestas_usuario) - respondidas

        porcentaje_actual = round(
            (
                correctas /
                max(1, correctas + incorrectas)
            ) * 100
        )

        ctk.CTkLabel(
            frame,
            text=(
                f"✅ Respondidas: {respondidas}\n"
                f"❓ Pendientes: {pendientes}"
            ),
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        ctk.CTkLabel(
            frame,
            text=f"🎯 Precisión: {porcentaje_actual}%",
            font=("Arial", 16, "bold")
        ).pack(pady=5)

        for i in range(len(preguntas_juego)):

            if respuestas_usuario[i] is None:

                texto = f"Pregunta {i+1} ❓"
                color = "orange"

            else:

                correcta = preguntas_juego[i]["correcta"]

                if respuestas_usuario[i] == correcta:

                    texto = f"Pregunta {i+1} ✅"
                    color = "lightgreen"

                else:

                    texto = f"Pregunta {i+1} ❌"
                    color = "#ff6666"

            ctk.CTkButton(
                frame,
                text=texto,
                text_color=color,
                command=lambda x=i: (
                    setattr(type("tmp", (), {}), "__dummy__", None),
                    resumen.destroy(),
                    ir_a_pregunta(x)
                )
            ).pack(
                fill="x",
                pady=5
            )

    def ir_a_pregunta(numero):

        nonlocal indice_actual

        indice_actual = numero

        mostrar_pregunta()

    def siguiente():

        nonlocal indice_actual

        # Buscar la siguiente pendiente
        for i in range(indice_actual + 1, len(preguntas_juego)):

            if respuestas_usuario[i] is None:

                indice_actual = i
                mostrar_pregunta()
                return

        # Si aún hay pendientes, mostrar advertencia
        if None in respuestas_usuario:

            pendientes = []

            for i, respuesta in enumerate(respuestas_usuario):

                if respuesta is None:
                    pendientes.append(str(i + 1))

            indice_actual = respuestas_usuario.index(None)

            messagebox.showwarning(
                "Preguntas pendientes",
                "No puedes finalizar el examen.\n\n"
                "Preguntas pendientes:\n\n"
                + ", ".join(pendientes[:15])
            )

            mostrar_pregunta()
            return

        # Si no hay pendientes, finalizar examen
        porcentaje = round(
            (correctas / len(preguntas_juego)) * 100
        )

        lbl_contador.configure(
            text="EXAMEN FINALIZADO"
        )

        lbl_pregunta.configure(
            text=(
                f"✅ Correctas: {correctas}\n"
                f"❌ Incorrectas: {incorrectas}\n\n"
                f"📊 Porcentaje: {porcentaje}%"
            )
        )

        frame_opciones.pack_forget()
        frame_nav.pack_forget()

        frame_resultado.configure(height=400)

        mostrar_reporte_en_pantalla()

    def anterior():

        nonlocal indice_actual

        if indice_actual > 0:

            indice_actual -= 1
            mostrar_pregunta()

    for i in range(4):

        btn = ctk.CTkButton(
            frame_opciones,
            text="",
            width=600,
            height=35,
            command=lambda x=i: validar(x)
        )

        btn.pack(
            fill="x",
            padx=10,
            pady=5
        )

        botones.append(btn)

    btn_anterior = ctk.CTkButton(
        frame_nav,
        text="⬅ Anterior",
        command=anterior
    )

    btn_anterior.pack(
        side="left",
        padx=10
    )

    btn_siguiente = ctk.CTkButton(
        frame_nav,
        text="Siguiente ➜",
        command=siguiente
    )

    btn_siguiente.pack(
        side="left",
        padx=10
    )
    
    
    btn_resumen = ctk.CTkButton(
        frame_nav,
        text="📋 Resumen",
        command=mostrar_resumen
    )

    btn_resumen.pack(
        side="left",
        padx=10
    )

    actualizar_estadisticas()
    mostrar_pregunta()
        
        
        
#Fin jueguito        
        
        
#cygnussssss

def ajustar_columnas(tabla):
    multiplicadores = {
        "Nombre": 5,
        "Correo": 6,
        "Teléfono": 3
    }

    for col in tabla["columns"]:
        valores_validos = [
            str(tabla.set(item, col))
            for item in tabla.get_children()
            if "---" not in tabla.item(item, "values")[0] and tabla.item(item, "values")[0].strip() != ""
        ]
        max_width = max([len(v) for v in valores_validos] + [len(col)])
        tabla.column(col, width=max_width * multiplicadores.get(col, 7))  # 7 por defecto si no está en el dict  # 7 por defecto si no está en el dict  # Ajusta el multiplicador si usas otra fuente


def mostrar_nuestros():
    # Obtener posición de la ventana principal
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal



    # Verificar si la ventana ya está abierta
    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "Contactos Nuestros":
            ventana.geometry(f"+{nueva_x}+{y}")
            ventana.lift()
            ventana.focus_force()
            return



    # Crear nueva ventana
    ventana_nuestros = ctk.CTkToplevel(root)
    ventana_nuestros.title("Contactos Nuestros")
    ventanas_hijas.append(ventana_nuestros)
    ventana_nuestros.transient(root)
    ventana_nuestros.geometry(f"530x180+{nueva_x}+{y}")
    ventana_nuestros.configure(fg_color="black")


    # Definir columnas y crear tabla
    columnas = ("Nombre", "Correo", "Teléfono")
    tabla = ttk.Treeview(ventana_nuestros, columns=columnas, show="headings")
    tabla.pack(expand=True, fill="both", padx=10, pady=5)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="w")  # El ancho se ajustará automáticamente

    # Insertar encabezado de categoría y contactos
    tabla.insert("", "end", values=("", "", ""))
    for contacto in contactos_nuestros:
        tabla.insert("", "end", values=contacto)
    tabla.insert("", "end", values=("", "", ""))  # Separador visual

    # Ajustar columnas automáticamente
    ajustar_columnas(tabla)


    # Estilo visual
    estilo = ttk.Style()
    estilo.theme_use("default")
    estilo.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white")
    estilo.map("Treeview", background=[("selected", "gray")])


    # Copiar contacto al hacer doble clic
    def copiar_contacto(event):
        item = tabla.selection()
        if item:
            valores = tabla.item(item, "values")
            if "---" in valores[0] or all(v == "" for v in valores):
                return
            texto = f"{valores[0]} ({valores[1]}) - {valores[2]}"
            ventana_nuestros.clipboard_clear()
            ventana_nuestros.clipboard_append(texto)
            ventana_nuestros.update()
            messagebox.showinfo("Copiado", f"Contacto copiado:\n\n{texto}")

    tabla.bind("<Double-1>", copiar_contacto)

    
# Define the list of contacts for "NUESTROS"
contactos_nuestros = sorted([
    ("Avaro León Henao", "alhenao@bancolombia.com.co", "312-739-7096"),
    ("Claudia Yaneth Uribe Mora", "cyuribe@bancolombia.com.co", "300-368-1375"),
    ("Eduer Ferney Quintero Arbelaez", "efquinte@bancolombia.com.co", "319-295-6941"),
    ("Edwin Fernando Rua", "edrua@bancolombia.com.co", "318-275-4726"),
    ("Jonatan Fernando Rojas Marin", "jofrojas@bancolombia.com.co", "302-416-6912"),
    ("Juan Pablo Rosero", "jurosero@bancolombia.com.co", "301-488-4056"),
    ("Mauricio Cardona Acosta", "macacost@bancolombia.com.co", "300-651-7017"),
], key=lambda x: x[0])




# Botón NUESTROS

btn_nuestros = ctk.CTkButton(subframe_botones_contactos, text="CYGNUS", command=mostrar_nuestros,
                         width=8, font=("Arial", 11, "bold"),
 height=BUTTON_HEIGHT, corner_radius=10 )
btn_nuestros.pack(side=tk.LEFT, padx=5)
btn_nuestros.bind("<Enter>", on_enter)
btn_nuestros.bind("<Leave>", on_leave)



# Botón GAME
btn_game = ctk.CTkButton(
    subframe_botones_contactos,
    #state="disabled",
    text="GAME",
    command=game,
    width=9,
    font=("Arial", 11, "bold"),
    height=BUTTON_HEIGHT,
    corner_radius=10
    #text_color_disabled="red" # Texto rojo cuando está deshabilitado
)

btn_game.pack(side=tk.LEFT, padx=5)
btn_game.bind("<Enter>", on_enter)
btn_game.bind("<Leave>", on_leave)

# Frame para el título y los botones de TURNOS
frame_turnos = ctk.CTkFrame(root, fg_color="#000000")
frame_turnos.pack(pady=1, fill="x")

label_turnos = ctk.CTkLabel(frame_turnos, text="TURNOS", font=("Arial", 12, "bold"), fg_color="#000000")
label_turnos.pack(  pady=(3, 0))


# Lista de integrantes
integrantes = [
    "Alvaro León Henao",
    "Claudia Yaneth Uribe Mora",
    "Edwin Fernando Rua",
    "Eduer Ferney Quintero",
    "Jonatan Fernando Rojas Marin",
    "Juan Pablo Rosero",
    "Mauricio Cardona Acosta"
]

# Función para seleccionar integrantes y copiar texto

def seleccionar_integrantes(turno):
    def mover_arriba():
        indices = listbox_seleccionados.curselection()
        if not indices: return
        for i in indices:
            if i > 0:
                texto = listbox_seleccionados.get(i)
                listbox_seleccionados.delete(i)
                listbox_seleccionados.insert(i - 1, texto)
                listbox_seleccionados.selection_set(i - 1)

    def mover_abajo():
        indices = listbox_seleccionados.curselection()
        if not indices: return
        for i in reversed(indices):
            if i < listbox_seleccionados.size() - 1:
                texto = listbox_seleccionados.get(i)
                listbox_seleccionados.delete(i)
                listbox_seleccionados.insert(i + 1, texto)
                listbox_seleccionados.selection_set(i + 1)



    def quitar_seleccionados():
        listbox_seleccionados.delete(0, tk.END)
        
    def confirmar_seleccion():
        seleccionados = listbox_seleccionados.get(0, tk.END)
        if len(seleccionados) < 1:
            messagebox.showwarning("Advertencia", "Selecciona al menos un integrante.")
            return

        if len(seleccionados) == 1:
            verbo = "continúo"
            nombres = ""
        else:
            verbo = "continuamos"
            if len(seleccionados) == 2:
                nombres = " y ".join(seleccionados)
            else:
                nombres = ", ".join(seleccionados[:-1]) + " y " + seleccionados[-1]

        if turno == "6-2":
            texto = f"Buenos Días, {verbo} por parte de Operación Cloud COES en el turno 06:00 am - 02:00 pm {nombres}"
        elif turno == "2-10":
            texto = f"Buenas Tardes, {verbo} por parte de Operación Cloud COES en el turno 02:00 pm - 10:00 pm {nombres}"
        else:
            texto = f"Buenas Noches, {verbo} por parte de Operación Cloud COES en el turno 10:00 pm - 06:00 am {nombres}"

        root.clipboard_clear()
        root.clipboard_append(texto)
        root.update()
        messagebox.showinfo("Copiado", "El texto ha sido copiado correctamente al portapapeles.")
        ventana_seleccion.destroy()

    def copiar_turno_individual():
        if turno == "6-2":
            texto = "Buenos Días, continúo por parte de Operación Cloud COES en el turno 06:00 am - 02:00 pm"
        elif turno == "2-10":
            texto = "Buenas Tardes, continúo por parte de Operación Cloud COES en el turno 02:00 pm - 10:00 pm"
        else:
            texto = "Buenas Noches, continúo por parte de Operación Cloud COES en el turno 10:00 pm - 06:00 am"

        root.clipboard_clear()
        root.clipboard_append(texto)
        root.update()
        messagebox.showinfo("Copiado", "Copiado correctamente al portapapeles.")

    ventana_seleccion = ctk.CTkToplevel(root)
    ventana_seleccion.transient(root)
    ventanas_hijas.append(ventana_seleccion)

    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal
    ventana_seleccion.geometry(f"235x580+{nueva_x}+{y}")
    ventana_seleccion.title("Seleccionar y Ordenar")
    ventana_seleccion.configure(fg_color="#000000")

    frame_contenido = ctk.CTkFrame(ventana_seleccion, fg_color="#000000")
    frame_contenido.pack(padx=10, pady=10, fill="both", expand=True)

    integrantes = [
        "Alvaro León Henao",
        "Claudia Yaneth Uribe Mora",
        "Edwin Fernando Rua",
        "Eduer Ferney Quintero",
        "Jonatan Fernando Rojas Marin",
        "Juan Pablo Rosero",
        "Mauricio Cardona Acosta"
    ]

    label_original = ctk.CTkLabel(frame_contenido, text="1. Selecciona los integrantes:", font=("Arial", 11, "bold"), fg_color="#000000")
    label_original.pack(pady=1)

    frame_listbox = ctk.CTkFrame(frame_contenido, fg_color="black")
    frame_listbox.pack(fill="x", padx=10, pady=1)
    listbox_original = tk.Listbox(frame_listbox, selectmode=tk.MULTIPLE, height=7)
    listbox_original.pack(fill="x", padx=10, pady=1)

    for nombre in integrantes:
        listbox_original.insert(tk.END, nombre)

    def pasar_seleccion():
        seleccionados = [listbox_original.get(i) for i in listbox_original.curselection()]
        if not seleccionados:
            messagebox.showwarning("Advertencia", "Selecciona al menos un integrante de la lista.")
            return
        listbox_seleccionados.delete(0, tk.END)
        for nombre in seleccionados:
            listbox_seleccionados.insert(tk.END, nombre)

    btn_pasar = ctk.CTkButton(frame_contenido, text="Añadir >>", command=pasar_seleccion, font=("Arial", 11, "bold"), height=25, width=70, corner_radius=10 )
    btn_pasar.pack(pady=1)

    label_seleccionados = ctk.CTkLabel(frame_contenido, text="2. Reordena (si es necesario):", font=("Arial", 11, "bold"), fg_color="#000000")
    label_seleccionados.pack(pady=1)

    listbox_seleccionados = tk.Listbox(frame_contenido, selectmode=tk.SINGLE, height=7)
    listbox_seleccionados.pack(fill="x", padx=10, pady=1)

    frame_mover = ctk.CTkFrame(frame_contenido, fg_color="#000000")
    frame_mover.pack(pady=1)

    btn_subir = ctk.CTkButton(frame_mover, text="▲ Subir", command=mover_arriba, font=("Arial", 10, "bold"), height=25, width=40, corner_radius=10)
    btn_subir.pack(side=tk.LEFT, padx=5)

    btn_bajar = ctk.CTkButton(frame_mover, text="▼ Bajar", command=mover_abajo, font=("Arial", 10, "bold"), height=25, width=40, corner_radius=10)
    btn_bajar.pack(side=tk.LEFT, padx=5)

    btn_quitar = ctk.CTkButton(
    frame_mover,
    text="X Borrar",
    command=quitar_seleccionados,
    font=("Arial", 10, "bold"),
    height=25,
    width=40,
    corner_radius=10
    )
    btn_quitar.pack(side=tk.LEFT, padx=5)


    btn_confirmar = ctk.CTkButton(frame_contenido, text="3. Generar", command=confirmar_seleccion, font=("Arial", 11, "bold"), height=25, width=70, corner_radius=10 )
    btn_confirmar.pack(pady=5)

    btn_turno_solo = ctk.CTkButton(frame_contenido, text="4. SOLO EN TURNO", command=copiar_turno_individual, font=("Arial", 11, "bold"), height=25, width=70)
    btn_turno_solo.pack(pady=5)


# Frame para los botones de turnos
frame_botones_turnos = ctk.CTkFrame(frame_turnos, fg_color="#000000")
frame_botones_turnos.pack(pady=1)



for turno in ["6-2", "2-10", "10-6"]:
    btn = ctk.CTkButton(
        frame_botones_turnos,
        text=turno,
        command=lambda t=turno: seleccionar_integrantes(t),
        height=BUTTON_HEIGHT,
        corner_radius=10,
        font=("Arial", 11, "bold"),
        width=4
    )
    btn.pack(side=tk.LEFT, padx=5)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)



frame_img = ctk.CTkFrame(root, fg_color="#000000")
frame_img.pack(pady=1)



def abrir_url(url):
    """Abre la URL dada en una nueva ventana del navegador."""
    try:
        webbrowser.open(url)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir la URL:\n{e}")
        
        
def copiar_url(url):
    try:
        root.clipboard_clear()
        root.clipboard_append(url)
        root.update()
        messagebox.showinfo(
            "Copiado",
            "URL copiada al portapapeles."
        )
    except Exception as e:
        messagebox.showerror(
            "Error",
            f"No se pudo copiar la URL:\n{e}"
        )       
        

def imagen_clicada(event):
    """Muestra la ventana de enlaces de Cygnus con scroll funcional y sin espacios blancos."""
    x = root.winfo_x()
    y = root.winfo_y()
    ancho_principal = root.winfo_width()
    nueva_x = x + ancho_principal



    for ventana in ventanas_hijas:
        if ventana.winfo_exists() and ventana.title() == "ENLACES CYGNUS":
            ventana.geometry(f"+{nueva_x}+{y}")
            ventana.lift()
            ventana.focus_force()
            return

    ventana_botones = ctk.CTkToplevel(root)
    ventana_botones.title("Enlaces Cygnus")
    ventanas_hijas.append(ventana_botones)
    ventana_botones.transient(root)
    ventana_botones.geometry(f"235x580+{nueva_x}+{y}")
    ventana_botones.configure(fg_color="black")
    ventana_botones.resizable(False, False)


#Canvas y scrollbar
    canvas = tk.Canvas(ventana_botones, bg="black", highlightthickness=0)
    scrollbar = ttk.Scrollbar(ventana_botones, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # Frame interno
    frame_botones = ctk.CTkFrame(canvas, fg_color="black")
    canvas_window = canvas.create_window((0, 0), window=frame_botones, anchor="nw")


    # Crear un Frame interior donde irán los botones
    frame_botones = ctk.CTkFrame(canvas, fg_color="black")
    canvas_window = canvas.create_window((0, 0), window=frame_botones, anchor="nw")

    # Ajustar el scroll y el ancho dinámico
    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig(canvas_window, width=canvas.winfo_width())

    frame_botones.bind("<Configure>", on_frame_configure)

    # Habilitar el desplazamiento con la rueda del mouse
    def on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", on_mousewheel)

    def abrir_url(url):
        try:
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la URL:\n{e}")

    # Lista de botones con sus colores originales
    botones_coloreados = [
        ("CYGNUS HOME", "https://bancolombia.sharepoint.com/teams/Cygnus-AWS/SitePages/TrainingHome.aspx", "#8297AD"),
        ("DoR CYGNUS", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/355216/DoR-CYGNUS-(Operaci%C3%B3n-Nube)", "#8297AD"),
        ("EQU0642 - CYGNUS", "https://grupobancolombia.visualstudio.com/Vicepresidencia Servicios de Tecnología/_boards/board/t/EQU0642 - CYGNUS/Lista de producto", "#8297AD"),
        ("HELIX", "https://bancolombia-smartit.onbmc.com/smartit/app/#/ticket-console", "#8297AD"),
        ("CATALOGO DE SERVICIOS", "https://bancolombia-dwp.onbmc.com/dwp/app/#/page/ohpsg1j4", "#8297AD"),
        ("AWS CONSOLA", "https://d-9067080964.awsapps.com/start#/", "#8297AD"),
        ("MODELO PIPELINES DE OPERACIÓN", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/400715/Modelo-Operativo-Pipelines-de-Operaci%C3%B3n", "#8297AD"),
        ("PLEXO KAIZEN", "https://kaizen.apps.bancolombia.com/plexo-view", "#54ADA2"),
        ("PLEXO CONFIGURACIÓN SERVICIOS", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/410958/Configuracion-de-servicios", "#54ADA2"),
        ("PLEXO MANUAL V2", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/414723/Manual-de-Plexo-V2", "#54ADA2"),
        ("PLEXO ERRORES SERVICIOS", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_wiki/wikis/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa.wiki/421586/5.-Librer%C3%ADa-de-errores", "#54ADA2"),
        ("PLEXO REPO", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_git/Cloud_cld0001001_cdk", "#54ADA2"),
        ("MAG NUBE", "https://mag.apps.bancolombia.com/admin", "#54ADA2"),
        ("DYNATRACE K8s EKS NODE", "https://lqy04258.apps.dynatrace.com/ui/apps/dynatrace.dashboards/dashboard/8e44de1b-bff6-48d6-af5b-f0dab16acc94", "#84b6f4"),
        ("SPOT IO", "https://console.spotinst.com/spt/auth/signIn", "#84b6f4"),
        ("TURNOS", "https://bancolombia.sharepoint.com/teams/Cygnus-AWS/Documentos%20compartidos/Forms/AllItems.aspx?csf=1&web=1&e=0CiWSA&cid=964ed0f6%2D600b%2D4cda%2D896b%2D902ce98784da&FolderCTID=0x012000E06B9948C00B8742B531A96F41506162&id=%2Fteams%2FCygnus%2DAWS%2FDocumentos%20compartidos%2FGeneral%2FTURNOS%20CYGNUS%20COES", "#CCB363"),
        ("VACACIONES", "https://bancolombia.sharepoint.com/:x:/r/teams/PlataformasyDisponibilidaddeTI/_layouts/15/Doc.aspx?sourcedoc=%7B3D2AC0FD-DEAD-4AF7-B354-6775428DF4DB%7D&file=Vacaciones%20CYGNUS.xlsx&action=default&mobileredirect=true", "#CCB363"),
        ("PROGRAMACIÓN HAPPY FRIDAY", "https://bancolombia.sharepoint.com/:x:/r/teams/Cygnus-AWS/_layouts/15/Doc.aspx?sourcedoc=%7B7B333C20-3584-4D0B-ACFA-00CDB1263EBE%7D&file=HAPPY%20FRIDAY%20Y%20CUMPLEA%C3%91OS%20CYGNUS.xlsx&action=default&mobileredirect=true", "#CCB363"),
        ("REPORTE HAPPY", "https://apps.powerapps.com/play/e/e2864d3e-473f-ef21-bdf1-87b70018b410/a/baa91c99-e5f2-4fe8-b992-d73a711c5c27?tenantId=b5e244bd-c492-495b-8b10-61bfd453e423&hint=4820c4ac-05e5-43c2-84c4-ab71e9346505&sourcetime=1792161875177", "#CCB363"),
        ("CARPETA CYGNUS ONE DRIVE", "https://bancolombia.sharepoint.com/teams/PlataformasyDisponibilidaddeTI/Documentos%20compartidos/Forms/AllItems.aspx?id=%2Fteams%2FPlataformasyDisponibilidaddeTI%2FDocumentos%20compartidos%2FGeneral%2F02%2E%20Areas%2FIntegrada%C2%A0Operaci%C3%B3n%20TI%202&viewid=57766697%2D4feb%2D4155%2Daa50%2D7e170cf7663f&csf=1&web=1&e=EkAc8b&FolderCTID=0x0120005E9D7AC01B2F224C9592BE475FCCCF12", "#CCB363"),
        ("CONECTADOS", "https://performancemanager8.successfactors.com/sf/start?_s.crb=aXY4tvGvZ%252bhWEJ65r%252bfyKs1XnEaUsD71QXK3e6RrN%252f8%253d", "#CCB363"),
        ("DIRECTORIO ACTIVO GRUPOS", "https://apps.powerapps.com/play/e/6bdfe354-f250-e0e7-941d-103fc5c5001d/a/903ea87a-6b3a-4311-b962-f96b75e674d6?tenantId=b5e244bd-c492-495b-8b10-61bfd453e423&hint=8bd66a5b-a6b7-43c4-8bdb-7d71972150ca&sourcetime=1757015480085&source=teamsLinkUnfurling", "#B85CCF"),
        ("PORTAL CONTINUIDAD TI", "https://apps.powerapps.com.mcas.ms/play/e/6bdfe354-f250-e0e7-941d-103fc5c5001d/a/ae958c49-5455-4e2e-9c83-b097b8f6bab7?hint=56941486-d7a0-4fbd-bbf4-44892f2cc618&sourcetime=1769187795465&tenantId=b5e244bd-c492-495b-8b10-61bfd453e423", "#B85CCF"),
        ("BÚSQUEDA PIPELINES", "https://bancolombia-is.onbmc.com/helix/index.html#/Autogestionados.Bancolombia/view/Autogestionados.Bancolombia:Servicios%20autogestionados", "#B85CCF"),
        ("GESTIONAR CAMBIOS TI", "https://bancolombia.sharepoint.com/sites/co-vsti/SitePages/sobre-nosotros_modelo-operativo_procesos_gestionar-cambios.aspx?xsdata=MDV8MDJ8fDdlNmJkODZkZDFiZDRiZDQ4YTgwMDhkZGVmZThjZTFmfGI1ZTI0NGJkYzQ5MjQ0NWI4YjEwNjFiZmQ0NTNlNDIzfDB8MHw2Mzg5MzA1MDUzMjYxMTU2Mjd8VW5rbm93bnxWR1ZoYlhOVFpXTjFjbWwwZVZObGNuWnBZMlY4ZXlKRFFTSTZJbFJsWVcxelgwRlVVRk5sY25acFkyVmZVMUJQVEU5R0lpd2lWaUk2SWpBdU1DNHdNREF3SWl3aVVDSTZJbGRwYmpNeUlpd2lRVTRpT2lKUGRHaGxjaUlzSWxkVUlqb3hNWDA9fDF8TDJOb1lYUnpMekU1T21GaU56bGlOV1ZoTFdVNVl6SXROR1l4TVMxaE16aGxMV000Tm1Oak9USTNZMk5sT1Y5bFlXVXlPVFppTWkwMFlqRmxMVFJoTVdRdFlUQmlZaTFoTVRZd01URmhPVGd3TmpaQWRXNXhMbWRpYkM1emNHRmpaWE12YldWemMyRm5aWE12TVRjMU56UTFNemN6TVRjME13PT18OTYyYWE2ZDdmNTZhNGE1YTNjMDcwOGRkZWZlOGNlMWZ8ZDU4NzVmNjI3OGUwNGU4Y2E5ZjUxNGM3NzE3ZTBhYWQ%3D&sdata=QlJkRWVIQVdLbGU3QWdVcEJENExja3FMQm1NQUZCK3BPaXpPOWFkZGJZdz0%3D&ovuser=b5e244bd-c492-495b-8b10-61bfd453e423%2Cefquinte%40bancolombia.com.co&OR=Teams-HL&CT=1757457468155&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA4MTUwMDcxNyIsIkhhc0ZlZGVlcmF0ZWRVc2VyIOmZhbHNlfQ%3D%3D", "#B85CCF"),
        ("ENLACE ADAs", "https://apps.powerapps.com/play/e/e2864d3e-473f-ef21-bdf1-87b70018b410/a/2f1efdd3-da4c-4f72-ac8b-b0d09458f2af?tenantId=b5e244bd-c492-495b-8b10-61bfd453e423&hint=305ac89c-4c3a-44c1-9f3a-6dfab5ba3733&source=sharebutton&sourcetime=1725047345897", "#B85CCF"),
        ("DOC PARA GESTIONAR UN ADA", "https://apps.powerapps.com/play/e/e2864d3e-473f-ef21-bdf1-87b70018b410/a/2f1efdd3-da4c-4f72-ac8b-b0d09458f2af?tenantId=b5e244bd-c492-495b-8b10-61bfd453e423&hint=305ac89c-4c3a-44c1-9f3a-6dfab5ba3733&source=sharebutton&sourcetime=1725047345897", "#B85CCF"),
        ("DETALLE DE SERVICIOS TI", "https://app.powerbi.com/groups/me/reports/7c5df237-df41-4786-9f74-db30647afa0a/ReportSection718900147a8739fba3f2?experience=power-bi", "#B85CCF"),
        ("SERVICE CONNECTIONS", "https://bancolombia.sharepoint.com/teams/OpsCloud/Lists/ops130001awsaccountspdn/AllItems.aspx?viewid=d28e16a3%2D89d9%2D499c%2Db5d4%2Ddd6923105fa0&OR=Teams%2DHL&CT=1755143640343&isSPOFile=1&ovuser=b5e244bd%2Dc492%2D495b%2D8b10%2D61bfd453e423%2Cefquinte%40bancolombia%2Ecom%2Eco&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNjA0MDQwMTcxOCJ9&linkOpenTime=1777389262573", "#B85CCF"),
        ("TABLERO INCIDENTES", "https:/imagen_ctk/app.powerbi.com/groups/8cee5892-cb93-4b95-91e6-818a6a710a60/reports/79a3b636-b047-4fe3-af58-304450a021e0/ReportSection?experience=power-bi", "#C44141"),
        ("TABLERO HAs", "https://grupobancolombia.visualstudio.com/Vicepresidencia%20Servicios%20de%20Tecnolog%C3%ADa/_dashboards/dashboard/1f9264bd-fee1-48a1-bfd5-a8508c67acfb", "#C44141"),
        ("TABLEROS CYGNUS", "https://bancolombia-ca1.onbmc.com/dashboards/d/ff9om66a2gw00d/crq-cygnus?orgId=1271008613&var-analistas=All&var-estado=All&from=now-5y&to=now", "#C44141"),
        ("RESTRICCIÓN CAMBIOS", "https://bancolombia.sharepoint.com/sites/co-vsti/SitePages/sobre-nosotros_modelo-operativo_procesos_gestionar-cambios.aspx?xsdata=MDV8MDJ8fDdlNmJkODZkZDFiZDRiZDQ4YTgwMDhkZGVmZThjZTFmfGI1ZTI0NGJkYzQ5MjQ0NWI4YjEwNjFiZmQ0NTNlNDIzfDB8MHw2Mzg5MzA1MDUzMjYxMTU2Mjd8VW5rbm93bnxWR1ZoYlhOVFpXTjFjbWwwZVZObGNuWnBZMlY4ZXlKRFFTSTZJbFJsWVcxelgwRlVVRk5sY25acFkyVmZVMUJQVEU5R0lpd2lWaUk2SWpBdU1DNHdNREF3SWl3aVVDSTZJbGRwYmpNeUlpd2lRVTRpT2lKUGRHaGxjaUlzSWxkVUlqb3hNWDA9fDF8TDJOb1lYUnpMekU1T21GaU56bGlOV1ZoTFdVNVl6SXROR1l4TVMxaE16aGxMV000Tm1Oak9USTNZMk5sT1Y5bFlXVXlPVFppTWkwMFlqRmxMVFJoTVdRdFlUQmlZaTFoTVRZd01URmhPVGd3TmpaQWRXNXhMbWRpYkM1emNHRmpaWE12YldWemMyRm5aWE12TVRjMU56UTFNemN6TVRjME13PT18OTYyYWE2ZDdmNTZhNGE1YTNjMDcwOGRkZWZlOGNlMWZ8ZDU4NzVmNjI3OGUwNGU4Y2E5ZjUxNGM3NzE3ZTBhYWQ%3D&sdata=QlJkRWVIQVdLbGU3QWdVcEJENExja3FMQm1NQUZCK3BPaXpPOWFkZGJZdz0%3D&ovuser=b5e244bd-c492-495b-8b10-61bfd453e423%2Cefquinte%40bancolombia.com.co&OR=Teams-HL&CT=1757457468155&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA4MTUwMDcxNyIsIkhhc0ZlZGVlcmF0ZWRVc2VyIOmZhbHNlfQ%3D%3D", "#D3DF68"),
        ("STAND BY", "https://bancolombia.sharepoint.com/sites/co-vsti/Lists/Programacin%20Stand%20By/IMes.aspx?viewid=ab3bc15f%2Dcce7%2D45c3%2D9eb4%2D319d54502d52&useFiltersInViewXml=1&OR=Teams%2DHL&CT=1706593136683&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yMzExMzAyODcyNCIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D", "#D3DF68"),
        ("TURNOS EMMA", "https://bancolombia.sharepoint.com/sites/co-tst/SitePages/developers_plataformas_ambientes.aspx?xsdata=MDV8MDJ8fDliYjg5ZmVhZWE0MDRmMTg1YzFmMDhkZTYxOWVlYTkwfGI1ZTI0NGJkYzQ5MjQ5NWI4YjEwNjFiZmQ0NTNlNDIzfDB8MHw2MzkwNTU1MzIzMDEyNjIyMDJ8VW5rbm93bnxWR1ZoYlhOVFpXTjFjbWwwZVZObGNuWnBZMlY4ZXlKRFFTSTZJbFJsWVcxelgwRlVVRk5sY25acFkyVmZVMUJQVEU5R0lpd2lWaUk2SWpBdU1DNHdNREF3SWl3aVVDSTZJbGRwYmpNeUlpd2lRVTRpT2lKUGRHaGxjaUlzSWxkVUlqb3hNWDA9fDF8TDJOb1lYUnpMekU1T2pnNU16a3paREV5WmprMlpEUmlZek01T0dZd1kyUmpNMlkxWldJMk1UUmlRSFJvY21WaFpDNTJNaTl0WlhOellXZGxjeTh4TnpZNU9UVTJOREk0T0RFenxlMzAyMmFlZTdlNzU0YmE4MGM4ZjA4ZGU2MTllZWE5MHxjNzAwY2MyM2Y0NDE0M2M2YmQ0MjBjYWQwOTg0Y2E3Nw%3D%3D&sdata=Y1R5MkZQc09TL0swSy9Jd0tNd2l1eTRkeU1RNGhQcUNsY0R6dnJ4UVljUT0%3D&ovuser=b5e244bd-c492-495b-8b10-61bfd453e423%2Cefquinte%40bancolombia.com.co&OR=Teams-HL&CT=1770059822590&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNjAxMDQwMDkyNSIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D#standby", "#D3DF68")
    ]

    for texto_boton, url, color in botones_coloreados:

        frame_link = ctk.CTkFrame(
            frame_botones,
            fg_color="black"
        )
        frame_link.pack(fill="x", pady=1)

        # BOTÓN COPIAR (IZQUIERDA)
        btn_copy = ctk.CTkButton(
            frame_link,
            text="📋",
            width=20,
            command=lambda u=url: copiar_url(u),
            font=("Arial", 11, "bold"),
            fg_color=color,
            text_color="black",
            corner_radius=6
        )
        btn_copy.pack(side="left", padx=(0, 2))

        # BOTÓN URL (DERECHA)
        btn_url = ctk.CTkButton(
            frame_link,
            text=texto_boton,
            command=lambda u=url: abrir_url(u),
            font=("Arial", 10, "bold"),
            fg_color=color,
            text_color="black",
            corner_radius=6
        )
        btn_url.pack(side="left", fill="x", expand=True)

        btn_url.bind(
            "<Enter>",
            lambda e, b=btn_url: b.configure(fg_color="gray")
        )

        btn_url.bind(
            "<Leave>",
            lambda e, b=btn_url, c=color: b.configure(fg_color=c)
        )

        btn_copy.bind(
            "<Enter>",
            lambda e, b=btn_copy: b.configure(fg_color="gray")
        )

        btn_copy.bind(
            "<Leave>",
            lambda e, b=btn_copy, c=color: b.configure(fg_color=c)
        )


# Modificando la ruta de la imagen
# Modificando la ruta de la imagen
ruta_imagen = obtener_ruta_recurso("cygnussssss.png")

if os.path.exists(ruta_imagen):
    try:
        img = Image.open(ruta_imagen)
        img = img.resize((150, 110), Image.Resampling.LANCZOS)

        global imagen_ctk
        imagen_ctk = CTkImage(light_image=img, dark_image=img, size=(190, 150))

        label_img = CTkLabel(master=frame_img, image=imagen_ctk, text="", fg_color="black")
        label_img.pack(side="bottom", pady=5)
        label_img.bind("<Button-1>", imagen_clicada)
        label_img.bind("<Enter>", on_enter_image)
        label_img.bind("<Leave>", on_leave_image)


    except Exception as e:
        print("Error al cargar la imagen:", str(e))
else:
    print("⚠ Imagen no encontrada:", ruta_imagen)


# Frame para ENTREGAS
frame_entregas = ctk.CTkFrame(root, fg_color="#000000")
frame_entregas.pack(pady=(5, 10))

btn_ent1 = ctk.CTkButton(
    frame_entregas,
    text="ENT1",
##state="disabled",#
    command=ent1,
    height=BUTTON_HEIGHT,
    width=55,
    corner_radius=10,
    font=("Arial", 11, "bold"),
    text_color_disabled="red" # Texto rojo cuando está deshabilitado
)
btn_ent1.pack(side=tk.LEFT, padx=2)

btn_crqs = ctk.CTkButton(
    frame_entregas,
    text="CRQs",
##state="disabled",##
    command=entrega2,
    height=BUTTON_HEIGHT,
    width=55,
    corner_radius=10,
    font=("Arial", 11, "bold"),
    text_color_disabled="red" # Texto rojo cuando está deshabilitado
)
btn_crqs.pack(side=tk.LEFT, padx=2)

btn_helix = ctk.CTkButton(
    frame_entregas,
    text="HELIX",
    command=consultar_helix,
    height=BUTTON_HEIGHT,
    width=55,
    corner_radius=10,
    font=("Arial", 11, "bold")
)

btn_helix.pack(side=tk.LEFT, padx=2)

# Inicia el bucle de eventos de Tkinter
root.mainloop()

import tkinter as tk
from tkinter import font
import os #Para abrir otros archivos

#Funcion para abrir el formulario de matematicas
def formulario_matematicas():
    ventana.destroy() #Cierra la ventana actual
    #Abre el formulario de matematicas
    os.system("matematicas.py")

#Funcion para abrir el formulario de Ingles
def formulario_ingles():
    ventana.destroy() #Cierra la ventana actual
    #Abre el formulario de matematicas
    os.system("figurasIngles.py")
    
#Funcion para abrir el inicio de sesion
def inicio_sesion():
    ventana.destroy() #Cierra la ventana actual
    #Abre el formulario de matematicas
    os.system("inicioDeSsion.py")

#Crear ventana principal
ventana = tk.Tk()
ventana.title("Sistema de acceso")
ventana.geometry("350x200")
ventana.configure(bg="#f1b2e4") #color de fondo

#Fuente personalizada
fuente_titulo = font.Font(family="Helvetica", size=14, weight="bold")
fuente_normal = font.Font(family="Helvetica", size=10)

#Etiqueta de titulo
titulo = tk.Label(ventana, text="Menu principal",font=fuente_titulo, bg="#e990c7", fg="black")
titulo.pack(pady=(25, 10))

#Boton matematicas
boton_matematicas= tk.Button(
    ventana, text="Matematicas", 
    command=formulario_matematicas, 
    bg="#b45b88",
    fg="white",
    font=fuente_normal,
    padx=10,
    pady=5,
    activebackground="#b65390",
    relief="raised")
boton_matematicas.pack(pady=(25, 10))

#Boton ingles
boton_ingles= tk.Button(
    ventana, text="Ingles", 
    command=formulario_ingles, 
    bg="#b45b88",
    fg="white",
    font=fuente_normal,
    padx=10,
    pady=5,
    activebackground="#b65390",
    relief="raised")
boton_ingles.pack(pady=(25, 10))

#Boton para iniciar sesion
boton_sesion= tk.Button(
    ventana, text="Iniciar sesion", 
    command=inicio_sesion, 
    bg="#b45b88",
    fg="white",
    font=fuente_normal,
    padx=10,
    pady=5,
    activebackground="#b65390",
    relief="raised")
boton_sesion.pack(pady=(25, 10))
    


# Ejecutar
ventana.mainloop()
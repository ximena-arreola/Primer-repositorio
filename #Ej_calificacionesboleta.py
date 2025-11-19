#Ej_calificacionesboleta
#cbtis 89
#ximena lizeeth sanchez arreola

import tkinter as tk
from tkinter import messagebox
from tkinter import Toplevel

def calcular_promedios():
   for i in range(len(filas)):
      try:
         cal1 = float(filas[i][1].get())
         cal2 = float(filas[i][2].get())
         cal3 = float(filas[i][3].get())
         promedio = (cal1 + cal2 + cal3) / 3
         promedio_final = 0
         filas[i][4].config(text=f"{promedio:.2f}")            
      except ValueError:
            messagebox.showerror("Error",f"Calificaciones Inválidas")
      promedio_final = promedio 
      messagebox.showinfo("promedio",f"El promedio final es de:{promedio:.2f}")
        
def ventana_cali():
    ventana_cali=Toplevel (ventana)
    ventana_cali.title ("ventana calificaciones")
    ventana_cali.geometry("200x340")
    
    etiqueta=tk.Label (ventana_cali, text="Esta es una ventana calificacion ", font=("Arial", 14))
    etiqueta.pack(pady=10)
    
    boton_cerrar=tk.Button(ventana, text="cerrar", command=ventana_cali.destroy)
    boton_cerrar.pack(pady=10 )
    
# Crear ventana principal
ventana = tk.Tk()
ventana.title("Boleta de Calificaciones")

# Nombre del alumno
tk.Label(ventana, text="Nombre del alumno:").grid(row=0, column=0, sticky="w")
entry_nombre = tk.Entry(ventana, width=40)
entry_nombre.grid(row=0, column=1, columnspan=4, sticky="we")

# Encabezados de tabla
encabezados = ["Materia", "Unidad 1", "Unidad 2", "Unidad 3", "Promedio"]
for col, encabezado in enumerate(encabezados):
   tk.Label(ventana, text=encabezado, font=('Arial', 10, 'bold')).grid(row=1, column=col, padx=5, pady=5)

# Crear filas para materias (ejemplo: 5 materias)
filas = []
for i in range(3):
   fila = []
   # Materia
   entry_materia = tk.Entry(ventana)
   entry_materia.grid(row=i+2, column=0, padx=5, pady=5)
   fila.append(entry_materia)
   # Calificaciones
   for j in range(1, 4):
      entry_cal = tk.Entry(ventana, width=10)
      entry_cal.grid(row=i+2, column=j, padx=5)
      fila.append(entry_cal)
# Promedio (etiqueta, no editable)
label_promedio = tk.Label(ventana, text="0.00", width=10, bg="lightgray")
label_promedio.grid(row=i+2, column=4, padx=5)
fila.append(label_promedio)
filas.append(fila)

# Botón para calcular promedios
btn_calcular = tk.Button(ventana, text="Calcular Promedios", command=calcular_promedios)
btn_calcular.grid(row=7, column=0, columnspan=5, pady=10)

#boton_abrir =tk.Button(ventana, text="Abrir ventana calificaciones", command=ventana_cali)
#boton_abrir.pack(pady=10)

ventana.mainloop()
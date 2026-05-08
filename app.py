import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from logica import mostrar_historial,registrar_transferencia,guardar_cambios_usuario,obtener_datos_usuario,validar_usuario,crear_cuenta,comprobar_tablas,depositar_a_usuario,mostrar_cuentas_existentes, obtener_saldo,retirar_a_usuario,obtener_contrasena

comprobar_tablas()

ctk.set_appearance_mode("dark")

ventana = ctk.CTk()
ventana.geometry("700x500")
ventana.title("Sistema Bancario")

usuario_id = None  # Variable global para el ID del usuario logueado

# Frame sidebar izquierda
sidebar = ctk.CTkFrame(ventana, width=200, fg_color="#1a1a2e")
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Frame contenido derecha
contenido = ctk.CTkFrame(ventana, fg_color="#16213e")
contenido.pack(side="right", fill="both", expand=True)

# Título en sidebar
titulo = ctk.CTkLabel(sidebar, text="🏦 Mi Banco", font=("Arial", 18, "bold"), text_color="white")
titulo.pack(pady=30)

def limpiar_contenido():
    for widget in contenido.winfo_children():
        widget.destroy()

def guardar_cambios_perfil():
    nuevo_nombre = cambiar_nombre_entry.get()
    nueva_edad = cambiar_edad_entry.get()
    nueva_contrasena = cambiar_contrasena_entry.get()
    confirmar_contrasena = confirmar_contrasena_entry.get()

    if nueva_contrasena != confirmar_contrasena:
        ctk.CTkLabel(contenido, text="Las contraseñas no coinciden", text_color="red").pack(pady=10)
        return

    guardar_cambios_usuario(usuario_id, nuevo_nombre, nueva_edad, nueva_contrasena)
    ctk.CTkLabel(contenido, text="Cambios guardados con éxito", text_color="green").pack(pady=10)

def mostrar_editar_perfil():
    global cambiar_nombre_entry, cambiar_edad_entry, cambiar_contrasena_entry, confirmar_contrasena_entry
    limpiar_contenido()
    ctk.CTkLabel(contenido, text="Editar Perfil", font=("Arial", 24, "bold")).pack(pady=40)
    cambiar_nombre_entry = ctk.CTkEntry(contenido, placeholder_text="Nuevo nombre", width=300)
    cambiar_nombre_entry.pack(pady=15)

    cambiar_edad_entry = ctk.CTkEntry(contenido, placeholder_text="Nueva edad", width=300)
    cambiar_edad_entry.pack(pady=15)

    cambiar_contrasena_entry = ctk.CTkEntry(contenido, placeholder_text="Nueva contraseña", show="*", width=300)
    cambiar_contrasena_entry.pack(pady=15)

    confirmar_contrasena_entry = ctk.CTkEntry(contenido, placeholder_text="Confirmar contraseña", show="*", width=300)
    confirmar_contrasena_entry.pack(pady=15)

    bton_guardar = ctk.CTkButton(contenido, text="Guardar cambios", width=300,command=guardar_cambios_perfil)
    bton_guardar.pack(pady=20)

def mostrar_inicio():
    limpiar_contenido()
    ctk.CTkLabel(contenido, text="Bienvenido", font=("Arial", 24, "bold")).pack(pady=40)
    saldo = obtener_saldo(usuario_id)
    ctk.CTkLabel(contenido, text=f"Saldo actual: ${saldo}", font=("Arial", 16)).pack(pady=20)
    datos_usuario = obtener_datos_usuario(usuario_id)
    ctk.CTkLabel(contenido, text=f"Nombre: {datos_usuario[0]}", font=("Arial", 16)).pack(pady=5)
    ctk.CTkLabel(contenido, text=f"Edad: {datos_usuario[1]}", font=("Arial", 16)).pack(pady=5)

    editar_perfil_btn = ctk.CTkButton(contenido, text="Editar Perfil", width=200, command=mostrar_editar_perfil)
    editar_perfil_btn.pack(pady=20)



def depositar_fin():
    resultado = lista.get(lista.curselection())
    cuenta_id = resultado.split(" - ")[0]
    monto = entry_monto.get()
    
    if not cuenta_id.isdigit() or not monto.isdigit():
        label_error_deposito.configure(text="Por favor ingresa valores numéricos")
        return False
    
    if int(monto) <= 0:
        label_error_deposito.configure(text="El monto debe ser mayor a 0")
        return False
    
    if int(cuenta_id) == usuario_id:
        label_error_deposito.configure(text="No puedes depositar a tu propia cuenta")
        return False

    if contrasena_deposito.get() != obtener_contrasena(usuario_id):
        label_error_deposito.configure(text="La contraseña es incorrecta")
        return False

    depositar_a_usuario(cuenta_id, int(monto))
    label_error_deposito.configure(text="Depósito realizado con éxito", text_color="green")

def mostrar_depositar():
    global entry_monto, label_saldo, label_error_deposito, lista,contrasena_deposito
    limpiar_contenido()
    
    saldo = obtener_saldo(usuario_id)
    label_saldo = ctk.CTkLabel(contenido, text=f"Saldo actual: ${saldo}", font=("Arial", 16))
    label_saldo.pack(pady=20)
    
    ctk.CTkLabel(contenido, text="Depositar Dinero", font=("Arial", 24, "bold")).pack(pady=20)
    resultado = mostrar_cuentas_existentes()
    lista = tk.Listbox(contenido, width=50, height=5)
    for cuenta in resultado:
        lista.insert(tk.END, f"{cuenta[0]} - {cuenta[1]}")
    lista.pack(pady=15)

    entry_monto = ctk.CTkEntry(contenido, placeholder_text="Monto a depositar", width=300)
    entry_monto.pack(pady=15)

    contrasena_deposito = ctk.CTkEntry(contenido, placeholder_text="Contraseña", show="*", width=300)
    contrasena_deposito.pack(pady=15)
    
    label_error_deposito = ctk.CTkLabel(contenido, text="", text_color="red")
    label_error_deposito.pack(pady=5)
    
    ctk.CTkButton(contenido, text="Depositar", command=realizar_deposito, width=300).pack(pady=20)

def realizar_deposito():
    global usuario_id
    try:
        monto = int(entry_monto.get())
        if monto <= 0:
            label_error_deposito.configure(text="El monto debe ser mayor a 0")
            return
        depositar_a_usuario(usuario_id, monto)
        label_error_deposito.configure(text="Depósito realizado exitosamente", text_color="green")
        # Actualizar saldo
        saldo = obtener_saldo(usuario_id)
        label_saldo.configure(text=f"Saldo actual: ${saldo}")
        entry_monto.delete(0, 'end')
    except ValueError:
        label_error_deposito.configure(text="Por favor ingresa un monto válido")

def retirar_fin():
    try:
        monto = int(entry_monto_retiro.get())
        contrasena = entry_contrasena.get()
        
        if monto <= 0:
            label_error_retiro.configure(text="El monto debe ser mayor a 0")
            return
        
        saldo = obtener_saldo(usuario_id)
        if monto > saldo:
            label_error_retiro.configure(text="No tienes suficiente saldo")
            return
        
        if contrasena != obtener_contrasena(usuario_id):
            label_error_retiro.configure(text="Contraseña incorrecta")
            return
        
        retirar_a_usuario(usuario_id, monto)
        label_error_retiro.configure(text="Retiro realizado exitosamente", text_color="green")
        entry_monto_retiro.delete(0, 'end')
        
    except ValueError:
        label_error_retiro.configure(text="Monto inválido")

def mostrar_retirar():
    global entry_monto_retiro, label_error_retiro, entry_contrasena
    limpiar_contenido()
    
    saldo = obtener_saldo(usuario_id)
    ctk.CTkLabel(contenido, text=f"Saldo actual: ${saldo}", font=("Arial", 16)).pack(pady=20)
    
    ctk.CTkLabel(contenido, text="Retirar Dinero", font=("Arial", 24, "bold")).pack(pady=20)
    
    entry_monto_retiro = ctk.CTkEntry(contenido, placeholder_text="Monto a retirar", width=300)
    entry_monto_retiro.pack(pady=15)
    
    entry_contrasena = ctk.CTkEntry(contenido, placeholder_text="Contraseña", show="*", width=300)
    entry_contrasena.pack(pady=15)
    
    label_error_retiro = ctk.CTkLabel(contenido, text="", text_color="red")
    label_error_retiro.pack(pady=5)
    
    ctk.CTkButton(contenido, text="Retirar", command=retirar_fin, width=300).pack(pady=20)

def transferir():
    resultado = lista_transferencia.get(lista_transferencia.curselection())
    cuenta_id = resultado.split(" - ")[0]

    monto = entry_monto_transferencia.get()
    contrasena = entry_contrasena.get()

    if not cuenta_id.isdigit() or not monto.isdigit():
        label_error_transferencia.configure(text="Por favor ingresa valores numéricos")
        return False
    if int(monto) <= 0:
        label_error_transferencia.configure(text="El monto debe ser mayor a 0")
        return False
    if int(cuenta_id) == usuario_id:
        label_error_transferencia.configure(text="No puedes transferir a tu propia cuenta")
        return False
    if int(monto) > obtener_saldo(usuario_id):
        label_error_transferencia.configure(text="No tienes suficiente saldo para esta transferencia")
        return False
    if contrasena != obtener_contrasena(usuario_id):
        label_error_transferencia.configure(text="La contraseña es incorrecta")
        return False
    depositar_a_usuario(cuenta_id, int(monto))
    retirar_a_usuario(usuario_id, int(monto))
    registrar_transferencia(usuario_id, cuenta_id, int(monto))
    label_error_transferencia.configure(text="Transferencia realizada con éxito", text_color="green")

def mostrar_transferir():
    global entry_monto_transferencia, lista_transferencia,label_error_transferencia, entry_contrasena
    limpiar_contenido()
    ctk.CTkLabel(contenido, text="Transferir", font=("Arial", 24, "bold")).pack(pady=20)

    lista_transferencia = tk.Listbox(contenido, width=300, height=10)
    lista_transferencia.pack(pady=15)

    cuentas_existentes = mostrar_cuentas_existentes()
    cuentas_filtradas = [f"{cuenta[0]} - {cuenta[1]}" for cuenta in cuentas_existentes if cuenta[0] != usuario_id]
    for cuenta in cuentas_filtradas:
        lista_transferencia.insert(tk.END, cuenta)

    entry_monto_transferencia = ctk.CTkEntry(contenido, placeholder_text="Monto a transferir", width=300)
    entry_monto_transferencia.pack(pady=15)

    entry_contrasena = ctk.CTkEntry(contenido, placeholder_text="Contraseña", show="*", width=300)
    entry_contrasena.pack(pady=15)

    bton_transferir = ctk.CTkButton(contenido, text="Transferir", width=300,command=transferir)
    bton_transferir.pack(pady=20)

    label_error_transferencia = ctk.CTkLabel(contenido, text="", text_color="red")
    label_error_transferencia.pack(pady=5)


def mostrar_historial1():
    limpiar_contenido()
    ctk.CTkLabel(contenido, text="Historial", font=("Arial", 24, "bold")).pack(pady=20)

    tabla = ttk.Treeview(contenido, columns=("Tipo", "Cantidad", "Descripción", "Fecha"), show="headings")
    tabla.heading("Tipo", text="Tipo")
    tabla.heading("Cantidad", text="Cantidad")
    tabla.heading("Descripción", text="Descripción")
    tabla.heading("Fecha", text="Fecha")
    tabla.pack(pady=15)

    historial = mostrar_historial(usuario_id)
    for movimiento in historial:
        tabla.insert("", tk.END, values=(movimiento[0], movimiento[1], movimiento[2], movimiento[3]))



    

def registrar_fin():
    nombre = entry_nombre.get()
    edad = entry_edad.get()
    contrasena = entry_contrasena.get()
    contrasena_confirm = entry_contra_confirm.get()
    
    if contrasena != contrasena_confirm:
        error_reg.configure(text="Las contraseñas no coinciden")
        return False
    
    try:
        edad = int(edad)
    except ValueError:
        error_reg.configure(text="La edad debe ser un número")
        return False
    
    entry_nombre.delete(0, 'end')
    entry_edad.delete(0, 'end')
    entry_contrasena.delete(0, 'end')
    entry_contra_confirm.delete(0, 'end')

    crear_cuenta(nombre,edad,contrasena)
    mostrar_login()

def registrar_usuario():
    global entry_nombre,entry_edad,entry_contrasena,entry_contra_confirm, login_frame,error_reg
    login_frame.destroy()
    
    registro_frame = ctk.CTkFrame(ventana, fg_color="#16213e")
    registro_frame.pack(fill="both", expand=True)
    
    ctk.CTkLabel(registro_frame, text="Registrar Usuario", font=("Arial", 30, "bold")).pack(pady=40)
    
    entry_nombre = ctk.CTkEntry(registro_frame, placeholder_text="Nombre", width=300)
    entry_nombre.pack(pady=15)
    
    entry_edad = ctk.CTkEntry(registro_frame, placeholder_text="Edad", width=300)
    entry_edad.pack(pady=15)

    entry_contrasena = ctk.CTkEntry(registro_frame, placeholder_text="Contraseña", show="*", width=300)
    entry_contrasena.pack(pady=15)

    entry_contra_confirm = ctk.CTkEntry(registro_frame, placeholder_text="Confirmar Contraseña", show="*", width=300)
    entry_contra_confirm.pack(pady=15)

    error_reg = ctk.CTkLabel(registro_frame, text="", text_color="red")
    error_reg.pack(pady=5)

    ctk.CTkButton(registro_frame, text="Registrarse", command=registrar_fin, width=300).pack(pady=20)

def mostrar_login():
    global entry_contra,entry_usuario,error_in, login_frame
    sidebar.pack_forget()
    contenido.pack_forget()
    
    login_frame = ctk.CTkFrame(ventana, fg_color="#16213e")
    login_frame.pack(fill="both", expand=True)
    
    ctk.CTkLabel(login_frame, text="🏦 Mi Banco", font=("Arial", 30, "bold")).pack(pady=40)
    
    entry_usuario = ctk.CTkEntry(login_frame, placeholder_text="Usuario", width=300)
    entry_usuario.pack(pady=15)
    
    entry_contra = ctk.CTkEntry(login_frame, placeholder_text="Contraseña", show="*", width=300)
    entry_contra.pack(pady=15)

    error_in = ctk.CTkLabel(login_frame, text="", text_color="red")
    error_in.pack(pady=5)

    ctk.CTkButton(login_frame, text="Iniciar sesion", command=lambda: iniciar_sesion(entry_usuario, entry_contra, login_frame), width=300).pack(pady=20)
    
    label_re = ctk.CTkLabel(login_frame, text="¿No tienes cuenta? Regístrate aquí", text_color="#00BFFF", cursor="hand2")
    label_re.bind("<Button-1>", lambda e: registrar_usuario())
    label_re.pack(pady=10)

def iniciar_sesion(entry_usuario, entry_contra, login_frame):
    global usuario_id
    # aqui validas con tu database.py
    nombre = entry_usuario.get()
    contrasena = entry_contra.get()
    if nombre == "" or contrasena == "":
        error_in.configure(text="Por favor ingresa ambos campos")
        return False
    usuario_id = validar_usuario(nombre, contrasena)
    if usuario_id:
        login_frame.destroy()
        sidebar.pack(side="left", fill="y")
        contenido.pack(side="right", fill="both", expand=True)
        mostrar_inicio()
    else:
        error_in.configure(text="Usuario o contraseña incorrectos")

mostrar_login()

def cerrar_sesion():
    global usuario_id
    usuario_id = None
    mostrar_login()

botones = {
    "🏠 Inicio": mostrar_inicio,
    "💰 Depositar": mostrar_depositar,
    "💸 Retirar": mostrar_retirar,
    "🔄 Transferir": mostrar_transferir,
    "📜 Historial": mostrar_historial1,
    "🚪 Cerrar Sesión": cerrar_sesion
}

for nombre, funcion in botones.items():
    btn = ctk.CTkButton(
        sidebar,
        text=nombre,
        fg_color="transparent",
        hover_color="#0f3460",
        text_color="white",
        anchor="w",
        width=180,
        command=funcion
    )
    btn.pack(pady=5, padx=10)

ventana.mainloop()
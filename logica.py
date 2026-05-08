from conexion import conectar

def comprobar_tablas():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios(
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100),
            edad INT(100),
            contrasena VARCHAR(20),
            saldo INT
        )
        """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transferencias(
            id INT AUTO_INCREMENT PRIMARY KEY,
            emisor_id INT,
            receptor_id INT,
            monto INT,
            fecha DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimientos(
            id INT AUTO_INCREMENT PRIMARY KEY,
            usuario_id VARCHAR(50),
            tipo VARCHAR(200),
            cantidad INT,
            descripcion VARCHAR(200),
            fecha DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
    print("tablas cargadas")
    conexion.commit()
    conexion.close()

def crear_cuenta(nombre,edad,contrasena):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = "INSERT INTO usuarios (nombre,edad,contrasena) VALUES (%s,%s,%s)"

    valores = (nombre,edad,contrasena)

    cursor.execute(sql,valores)
    conexion.commit()
    conexion.close()

def obtener_saldo(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT tipo, cantidad FROM movimientos WHERE usuario_id = %s", (usuario_id,))
    movimientos = cursor.fetchall()
    conexion.close()

    saldo = 0
    for m in movimientos:
        if m[0] == "ingreso":
            saldo += m[1]
        elif m[0] == "egreso":
            saldo -= m[1]
    return saldo

def validar_usuario(nombre, contrasena):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE nombre = %s AND contrasena = %s", (nombre, contrasena))
    resultado = cursor.fetchone()
    conexion.close()
    return resultado[0] if resultado else None

def depositar_a_usuario(usuario_id, monto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO movimientos (usuario_id, tipo, cantidad, descripcion) VALUES (%s, 'ingreso', %s, 'Depósito')", (usuario_id, monto))
    conexion.commit()
    conexion.close()

def obtener_datos_usuario(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, edad FROM usuarios WHERE id = %s", (usuario_id,))
    datos = cursor.fetchone()
    conexion.close()
    return datos

def retirar_a_usuario(usuario_id, monto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO movimientos (usuario_id, tipo, cantidad, descripcion) VALUES (%s, 'egreso', %s, 'Retiro')", (usuario_id, monto))
    conexion.commit()
    conexion.close()

def obtener_contrasena(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT contrasena FROM usuarios WHERE id = %s", (usuario_id,))
    resultado = cursor.fetchone()
    conexion.close()
    return resultado[0] if resultado else None

def obtener_datos_usuario(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, edad FROM usuarios WHERE id = %s", (usuario_id,))
    resultado = cursor.fetchone()
    conexion.close()
    return resultado if resultado else None

def mostrar_cuentas_existentes():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre FROM usuarios")
    cuentas = cursor.fetchall()
    conexion.close()
    return cuentas

def guardar_cambios_usuario(usuario_id, nuevo_nombre, nueva_edad, nueva_contrasena):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("UPDATE usuarios SET nombre = %s, edad = %s, contrasena = %s WHERE id = %s", (nuevo_nombre, nueva_edad, nueva_contrasena, usuario_id))
    conexion.commit()
    conexion.close()

def registrar_transferencia(emisor_id, receptor_id, monto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO transferencias (emisor_id, receptor_id, monto) VALUES (%s, %s, %s)", (emisor_id, receptor_id, monto))
    conexion.commit()
    conexion.close()

def mostrar_historial(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT tipo, cantidad, descripcion, fecha FROM movimientos WHERE usuario_id = %s ORDER BY fecha DESC", (usuario_id,))
    historial = cursor.fetchall()
    conexion.close()
    return historial
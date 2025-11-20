from flask import Flask, request, render_template, jsonify
import sqlite3
import os
import json
from datetime import datetime

app = Flask(__name__)

# Configuración de la base de datos
DATABASE_PATH = 'database/consultas.db'

def init_db():
    """Inicializa la base de datos con algunas tablas de ejemplo"""
    if not os.path.exists('database'):
        os.makedirs('database')
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Crear tabla de usuarios de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            direccion TEXT,
            telefono INTEGER,      
            email TEXT UNIQUE NOT NULL
            
        );
    ''')
    
    # Crear tabla de productos de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cuenta INTEGER,
            tipo TEXT,
            monto INTEGER        
        );
    ''')
    
    
    # Crear tabla de ventas de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pagos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prestamo VARCHAR,
            monto_pagado INTEGER,
            metodo_pago TEXT
        );
    ''')
   
    # Crear tabla de ventas de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT,
            tipo TEXT,
            saldo INTEGER,
            estado TEXT  
        );    
    ''')
 # Crear tabla de ventas de ejemplo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS prestamo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            monto INTEGER,
            tasa_interes FLOAT,
            estado TEXT
        );     
    ''')
    
    # Insertar datos de ejemplo si no existen
    cursor.execute('SELECT COUNT(*) FROM usuarios')
    if cursor.fetchone()[0] == 0:
        usuarios_ejemplo = [
            ("Sebastian","cr 2 8-34",3105812482,"sebastian163@gmail.com"),
            ("Santiago","cr 3 8-44",3135355489,"santiago163@gmail.com"),
            ("Julian","cr 4 2-54",3105889489,"julian163@gmail.com"),
            ("Alejandro","cr 7 8-44",3115875489,"alejandro163@gmail.com"),
            ("Andres","cr 9 6-43",3005875489,"andres163@gmail.com"),
            ("Juan diego","cr 7 7-44",312545489,"juandiego163@gmail.com"),
            ("Alejandra","cr 8 8-45",3175125489,"alejandra163@gmail.com"),
            ("Pedro","cr 3 8-74",3001275489,"pedro163@gmail.com"),
            ("Hernan","cr 9 8-44",3105875489,"hernan163@gmail.com"),
            ("William","cr 3 3-44",3105875489,"william163@gmail.com"),
            ("Elizabeth","cr 7 8-44",3105875489,"elizabeth163@gmail.com"),
            ("Juan sebastian","cr 7 8-44",3105875489,"juansebastian163@gmail.com"),
            ("Ararat","cr 10 8-48",3105115489,"ararat163@gmail.com"),
            ("Andrey","cr 8-12",3105875489,"andrey163@gmail.com"),
            ("Yerson","cr 7 1-51",3105872289,"yerson163@gmail.com"),
            ("Didier","cr 10 8-75",3105871289,"didier163@gmail.com"),
            ("Alfredo","cr 11 4-89",3105873289,"alfredo163@gmail.com"),
            ("Yenny","cr 17 4-12",3101875488,"yenny163@gmail.com"),
            ("Steven","cr 8 8-44",3109875487,"steven163@gmail.com")
        ]    
        cursor.executemany('INSERT INTO usuarios (nombre, direccion , telefono, email  ) VALUES (?, ?, ?, ?)', usuarios_ejemplo)
        
        productos_ejemplo = [
            (100542341,"corriente",1046452),
            (120031464,"corriente",2421645),
            (136004114,"ahorros",1541214),
            (136454411,"corriente",4456978),
            (130042411,"ahorros",4654214),
            (111645411,"ahorros",4234254),
            (116424491,"corriente",8412234),
            (176884411,"corriente",7412123),
            (194452711,"ahorros",1784112),
            (136454211,"corriente",5124569),
            (133332411,"ahorros",2785123),
            (134452411,"ahorros",7452231),
            (131424411,"corriente",600000),
            (145411211,"corriente",3210458),
            (136424418,"ahorros",3145879),
            (136424441,"ahorros",2147896),
            (134524221,"corriente",6454689),
            (133382411,"ahorros",8456874),
            (100644411,"ahorros",3478963),
            (136420411,"ahorros",2123456)
        ]
        cursor.executemany('INSERT INTO productos (cuenta, tipo, monto) VALUES (?, ?, ?)', productos_ejemplo)
        
        ventas_ejemplo = [
            (5000000,3200000,"efectivo"),
            (7000000,1000000,"trasnferencia"),
            (3000000,2000000,"trasnferencia"),
            (2000000,2000000,"efectivo"),
            (8000000,2000000,"trasnferencia"),
            (2000000,1000000,"efectivo"),
            (9000000,5500000,"efectivo"),
            (10000000,1500000,"trasnferencia"),
            (1000000,900000,"trasnferencia"),
            (2000000,1500000,"efectivo"),
            (3000000,1500000,"trasnferencia"),
            (2000000,500000,"trasnferencia"),
            (9000000,6500000,"efectivo"),
            (4000000,3500000,"trasnferencia"),
            (4000000,2500000,"efectivo"),
            (1000000,200000,"trasnferencia"),
            (7000000,1500000,"efectivo"),
            (9000000,8500000,"trasnferencia"),
            (3000000,1900000,"efectivo"),
            (2000000,1700000,"trasnferencia")
        ]
        cursor.executemany('INSERT INTO pagos (prestamo, monto_pagado, metodo_pago) VALUES (?, ?, ?)', ventas_ejemplo)
         
        ventas_ejemplo = [
         
            ("sebassala25","ahorros",120000,"abierta"),
            ("alexher45","corriente",60000,"cerrada"),
            ("mausala25","ahorros",2230000,"abierta"),
            ("juandiegop56","corriente",620000,"cerrada"),
            ("pedrohe413","ahorros",720000,"cerrada"),
            ("santiag01","corriente",820000,"abierta"),
            ("jerferr58","ahorros",220000,"cerrada"),
            ("sala88","ahorros",420000,"abierta"),
            ("fernando4","corriente",10000,"cerrada"),
            ("anajk45","corriente",3320000,"abierta"),
            ("isabelass","ahorros",450000,"abierta"),
            ("sebasfe41","corriente",30000,"cerrada"),
            ("elizaped4","ahorros",20000,"cerrada"),
            ("didier499","corriente",1110000,"abierta"),
            ("camila4","ahorros",5220000,"abierta"),
            ("adrianperez12","corriente",90000,"cerrada"),
            ("valery444","ahorros",980000,"cerrada"),
            ("sanfer00","corriente",9950000,"abierta"),
            ("ssal90","ahorros",1000,"abierta"),
            ("sara12","corriente",27000,"abierta"),
            ("cristianhernan45","ahorros",190000,"abierta")
        ]
        
        cursor.executemany('INSERT INTO ventas (usuario, tipo, saldo, estado) VALUES (?, ?, ?, ?)', ventas_ejemplo)
        
        ventas_ejemplo = [
         
            (100000,5.2, "aceptado"),
            (200000,5.2, "aceptado"),
            (700000,5.2, "rechazado"),
            (9800000,5.2, "aceptado"),
            (1100000,5.2, "rechazado"),
            (1600000,5.2, "rechazado"),
            (3200000,5.2, "aceptado"),
            (2200000,5.2, "rechazado"),
            (800000,5.2, "rechazado"),
            (8800000,5.2, "aceptado"),
            (9900000,5.2, "rechazado"),
            (4400000,5.2, "aceptado"),
            (400000,5.2, "rechazado"),
            (20000000,5.2, "aceptado"),
            (9700000,5.2, "rechazado"),
            (9500000,5.2, "aceptado"),
            (1060000,5.2, "rechazado"),
            (3020000,5.2, "aceptado"),
            (9980000,5.2, "rechazado"),
            (6000000,5.2, "aceptado")

        ]
        
        cursor.executemany('INSERT INTO prestamo (monto, tasa_interes, estado) VALUES (?, ?, ?)', ventas_ejemplo)
    conn.commit()
    conn.close()

def execute_query(query, params=None):
    """Ejecuta una consulta SQL y retorna los resultados"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        # Determinar si es una consulta SELECT o una operación de modificación
        if query.strip().upper().startswith('SELECT'):
            results = [dict(row) for row in cursor.fetchall()]
            columns = [description[0] for description in cursor.description]
        else:
            conn.commit()
            results = {"affected_rows": cursor.rowcount, "message": "Query executed successfully"}
            columns = []
        
        conn.close()
        return {"success": True, "data": results, "columns": columns}
    
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.route('/')
def index():
    """Página principal con el formulario para consultas SQL"""
    return render_template('index.html')

@app.route('/execute', methods=['POST'])
def execute_sql():
    """Endpoint para ejecutar consultas SQL"""
    data = request.get_json()
    query = data.get('query', '').strip()
    
    if not query:
        return jsonify({"success": False, "error": "Query cannot be empty"})
    
    result = execute_query(query)
    return jsonify(result)

@app.route('/schema')
def get_schema():
    """Endpoint para obtener el esquema de la base de datos"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Obtener información de las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        tables = cursor.fetchall()
        
        schema = {}
        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            schema[table_name] = [{"name": col[1], "type": col[2], "nullable": not col[3], "primary_key": bool(col[5])} for col in columns]
        
        conn.close()
        return jsonify({"success": True, "schema": schema})
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route('/examples')
def get_examples():
    """Endpoint que retorna consultas SQL de ejemplo"""
    examples = [
        {
            "title": "Listar todos los usuarios",
            "query": "SELECT * FROM usuarios;"
        },
        {
            "title": "Productos con precio mayor a 100",
            "query": "SELECT * FROM productos WHERE precio > 100;"
        },
        {
            "title": "Contar usuarios por edad",
            "query": "SELECT edad, COUNT(*) as cantidad FROM usuarios GROUP BY edad ORDER BY edad;"
        },
        {
            "title": "Ventas con información de usuarios y productos",
            "query": """SELECT 
                v.id as venta_id,
                u.nombre as usuario,
                p.nombre as producto,
                v.cantidad,
                v.fecha_venta
            FROM ventas v
            JOIN usuarios u ON v.usuario_id = u.id
            JOIN productos p ON v.producto_id = p.id
            ORDER BY v.fecha_venta DESC;"""
        },
        {
            "title": "Insertar nuevo usuario",
            "query": "INSERT INTO usuarios (nombre, email, edad) VALUES ('Nuevo Usuario', 'nuevo@email.com', 25);"
        },
        {
            "title": "Actualizar precio de producto",
            "query": "UPDATE productos SET precio = 899.99 WHERE nombre = 'Laptop';"
        }
    ]
    return jsonify({"examples": examples})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
    app.run(host='0.0.0.0', port=5000, debug=True)
# from flask import Flask, request, render_template, jsonify
# import sqlite3
# import os
# import json
# from datetime import datetime

# app = Flask(__name__)

# # Configuración de la base de datos
# DATABASE_PATH = 'database/consultas.db'

# def init_db():
#     """Inicializa la base de datos con algunas tablas de ejemplo"""
#     if not os.path.exists('database'):
#         os.makedirs('database')
    
#     conn = sqlite3.connect(DATABASE_PATH)
#     cursor = conn.cursor()
    
#     # Crear tabla de usuarios de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS usuario (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             nombre TEXT NOT NULL,
#             direccion TEXT,
#             telefono INTEGER,
#             email TEXT UNIQUE NOT NULL,
#             fecha_registro DATE DEFAULT CURRENT_DATE
#         )
#     ''')
    
#     # Crear tabla de productos de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS productos (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             nombre TEXT NOT NULL,
#             precio REAL NOT NULL,
#             categoria TEXT,
#             stock INTEGER DEFAULT 0
#         )
#     ''')
    
#     # Crear tabla de ventas de ejemplo
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS ventas (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             usuario_id INTEGER,
#             producto_id INTEGER,
#             cantidad INTEGER,
#             fecha_venta DATETIME DEFAULT CURRENT_TIMESTAMP,
#             FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
#             FOREIGN KEY (producto_id) REFERENCES productos (id)
#         )
#     ''')
    
#     # Insertar datos de ejemplo si no existen
#     cursor.execute('SELECT COUNT(*) FROM usuario')
#     if cursor.fetchone()[0] == 0:
#         usuarios_ejemplo = [
#             ("Sebastian","cr 2 8-34",3105812482,"sebastian163@gmail.com"),
#             ("Santiago","cr 3 8-44",3135355489,"santiago163@gmail.com"),
#             ("Julian","cr 4 2-54",3105889489,"julian163@gmail.com"),
#             ("Alejandro","cr 7 8-44",3115875489,"alejandro163@gmail.com"),
#             ("Andres","cr 9 6-43",3005875489,"andres163@gmail.com"),
#             ("Juan diego","cr 7 7-44",312545489,"juandiego163@gmail.com"),
#             ("Alejandra","cr 8 8-45",3175125489,"alejandra163@gmail.com"),
#             ("Pedro","cr 3 8-74",3001275489,"pedro163@gmail.com"),
#             ("Hernan","cr 9 8-44",3105875489,"hernan163@gmail.com"),
#             ("William","cr 3 3-44",3105875489,"william163@gmail.com"),
#             ("Elizabeth","cr 7 8-44",3105875489,"elizabeth163@gmail.com"),
#             ("Juan sebastian","cr 7 8-44",3105875489,"juansebastian163@gmail.com"),
#             ("Ararat","cr 10 8-48",3105115489,"ararat163@gmail.com"),
#             ("Andrey","cr 8-12",3105875489,"andrey163@gmail.com"),
#             ("Yerson","cr 7 1-51",3105872289,"yerson163@gmail.com"),
#             ("Didier","cr 10 8-75",3105871289,"didier163@gmail.com"),
#             ("Alfredo","cr 11 4-89",3105873289,"alfredo163@gmail.com"),
#             ("Yenny","cr 17 4-12",3101875488,"yenny163@gmail.com"),
#             ("Steven","cr 8 8-44",3109875487,"steven163@gmail.com") 
# ]
#         cursor.executemany('INSERT INTO usuario (nombre,direccion,telefono,email) VALUES (?, ?, ?, ?)', usuarios_ejemplo)
   
#     cursor.execute('SELECT COUNT(*) FROM usuario')
#     if cursor.fetchone()[0] == 0:
#         usuarios_ejemplo = [
#             (100542341,"corriente",1046452),
#             (120031464,"corriente",2421645),
#             (136004114,"ahorros",1541214),
#             (136454411,"corriente",4456978),
#             (130042411,"ahorros",4654214),
#             (111645411,"ahorros",4234254),
#             (116424491,"corriente",8412123),
#             (194452711,"ahorros",1784112),
#             (136454211,"corriente",5124569),
#             (133332411,"ahorros",2785123),
#             (134452411,"ahorros",7452231),
#             (131424411,"corriente",600000),
#             (145411211,"corriente",3210458),
#             (136424418,"ahorros",3145879),
#             (136424441,"ahorros",2147896),
#             (134524221,"corriente",6454689),
#             (133382411,"ahorros",8456874),
#             (100644411,"ahorros",3478963),
#             (136420411,"ahorros",2123456)
# ]
#         cursor.executemany('INSERT INTO transaccion (cuenta,tipo,monto,) VALUES (?, ?, ?,)', usuarios_ejemplo)
    
#     cursor.execute('SELECT COUNT(*) FROM usuario')
#     if cursor.fetchone()[0] == 0:
#         usuarios_ejemplo = [
#             (5000000,3200000,"efectivo"),
#             (7000000,1000000,"trasnferencia"),
#             (3000000,2000000,"trasnferencia"),
#             (2000000,2000000,"efectivo"),
#             (8000000,2000000,"trasnferencia"),
#             (2000000,1000000,"efectivo"),
#             (9000000,5500000,"efectivo"),
#             (10000000,1500000,"trasnferencia"),
#             (1000000,900000,"trasnferencia"),
#             (2000000,1500000,"trasnferencia"),
#             (2000000,500000,"trasnferencia"),
#             (9.000000,6500.000,"efectivo"),
#             (4000000,3500.000,"trasnferencia"),
#             (4000000,2500000,"efectivo"),
#             (1000000,200000,"trasnferencia"),
#             (7000000,1500000,"efectivo"),
#             (9000000,8500000,"trasnferencia"),
#             (3000000,1900000,"efectivo"),
#             (2000000,1700000,"trasnferencia")
# ]
#         cursor.executemany('INSERT INTO pago_prestamo(prestamo,monto_pagado,metodo_pago) VALUES (?, ?, ?,)', usuarios_ejemplo)
        
#         # productos_ejemplo = [
#         #     ('Laptop', 999.99, 'Electrónicos', 15),
#         #     ('Mouse', 25.50, 'Accesorios', 50),
#         #     ('Teclado', 45.00, 'Accesorios', 30),
#         #     ('Monitor', 299.99, 'Electrónicos', 20),
#         #     ('Silla Gaming', 199.99, 'Muebles', 8)
#         # ]
#         # cursor.executemany('INSERT INTO productos (nombre, precio, categoria, stock) VALUES (?, ?, ?, ?)', productos_ejemplo)
        
#         # ventas_ejemplo = [
#         #     (1, 1, 1),
#         #     (2, 2, 2),
#         #     (1, 3, 1),
#         #     (3, 1, 1),
#         #     (4, 4, 1)
#         # ]
#         # cursor.executemany('INSERT INTO ventas (usuario_id, producto_id, cantidad) VALUES (?, ?, ?)', ventas_ejemplo)
    
#     conn.commit()
#     conn.close()

# def execute_query(query, params=None):
#     """Ejecuta una consulta SQL y retorna los resultados"""
#     try:
#         conn = sqlite3.connect(DATABASE_PATH)
#         conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
#         cursor = conn.cursor()
        
#         if params:
#             cursor.execute(query, params)
#         else:
#             cursor.execute(query)
        
#         # Determinar si es una consulta SELECT o una operación de modificación
#         if query.strip().upper().startswith('SELECT'):
#             results = [dict(row) for row in cursor.fetchall()]
#             columns = [description[0] for description in cursor.description]
#         else:
#             conn.commit()
#             results = {"affected_rows": cursor.rowcount, "message": "Query executed successfully"}
#             columns = []
        
#         conn.close()
#         return {"success": True, "data": results, "columns": columns}
    
#     except Exception as e:
#         return {"success": False, "error": str(e)}

# @app.route('/')
# def index():
#     """Página principal con el formulario para consultas SQL"""
#     return render_template('index.html')

# @app.route('/execute', methods=['POST'])
# def execute_sql():
#     """Endpoint para ejecutar consultas SQL"""
#     data = request.get_json()
#     query = data.get('query', '').strip()
    
#     if not query:
#         return jsonify({"success": False, "error": "Query cannot be empty"})
    
#     result = execute_query(query)
#     return jsonify(result)

# @app.route('/schema')
# def get_schema():
#     """Endpoint para obtener el esquema de la base de datos"""
#     try:
#         conn = sqlite3.connect(DATABASE_PATH)
#         cursor = conn.cursor()
        
#         # Obtener información de las tablas
#         cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
#         tables = cursor.fetchall()
        
#         schema = {}
#         for table in tables:
#             table_name = table[0]
#             cursor.execute(f"PRAGMA table_info({table_name})")
#             columns = cursor.fetchall()
#             schema[table_name] = [{"name": col[1], "type": col[2], "nullable": not col[3], "primary_key": bool(col[5])} for col in columns]
        
#         conn.close()
#         return jsonify({"success": True, "schema": schema})
    
#     except Exception as e:
#         return jsonify({"success": False, "error": str(e)})

# @app.route('/examples')
# def get_examples():
#     """Endpoint que retorna consultas SQL de ejemplo"""
#     examples = [
#         {
#             "title": "Listar todos los usuarios",
#             "query": "SELECT * FROM usuarios;"
#         },
#         {
#             "title": "Productos con precio mayor a 100",
#             "query": "SELECT * FROM productos WHERE precio > 100;"
#         },
#         {
#             "title": "Contar usuarios por edad",
#             "query": "SELECT edad, COUNT(*) as cantidad FROM usuarios GROUP BY edad ORDER BY edad;"
#         },
#         {
#             "title": "Ventas con información de usuarios y productos",
#             "query": """SELECT 
#                 v.id as venta_id,
#                 u.nombre as usuario,
#                 p.nombre as producto,
#                 v.cantidad,
#                 v.fecha_venta
#             FROM ventas v
#             JOIN usuarios u ON v.usuario_id = u.id
#             JOIN productos p ON v.producto_id = p.id
#             ORDER BY v.fecha_venta DESC;"""
#         },
#         {
#             "title": "Insertar nuevo usuario",
#             "query": "INSERT INTO usuarios (nombre, email, edad) VALUES ('Nuevo Usuario', 'nuevo@email.com', 25);"
#         },
#         {
#             "title": "Actualizar precio de producto",
#             "query": "UPDATE productos SET precio = 899.99 WHERE nombre = 'Laptop';"
#         }
#     ]
#     return jsonify({"examples": examples})

# if __name__ == '__main__':
#     init_db()
#     app.run(host='0.0.0.0', port=5000, debug=True)
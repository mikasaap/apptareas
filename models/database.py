import sqlite3
from werkzeug.security import generate_password_hash

def get_db_connection():
    conn = sqlite3.connect('tareas.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Crear tabla users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
        )
    ''')
    
    # Crear tabla tasks
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed INTEGER NOT NULL DEFAULT 0,  -- Cambié BOOLEAN por INTEGER
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Verificar si el usuario ya existe antes de insertar
    cursor.execute('SELECT id FROM users WHERE username = ?', ('miguel',))
    if cursor.fetchone() is None:
        hashed_password = generate_password_hash('1571mdrm')
        cursor.execute('''
            INSERT INTO users (username, password_hash) 
            VALUES (?, ?)
        ''', ('miguel', hashed_password))
        print("✓ Usuario 'miguel' creado exitosamente")
    else:
        print("ℹ Usuario 'miguel' ya existe")
    cursor.execute('''
        INSERT INTO tasks (title, description, completed, user_id) 
        VALUES (?, ?, ?, ?)
    ''', ('Tarea de ejemplo', 'Esta es una tarea de ejemplo para el usuario miguel.', 0, 1))
    conn.commit()
    conn.close()
    print("✓ Base de datos inicializada")

if __name__ == '__main__':
    init_db()
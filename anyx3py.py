import sqlite3


def get_connection(db_file="anyx3.db"):
    """Create a database connection to the SQLite database specified by db_file."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to database: {db_file}")
    except sqlite3.Error as e:
        print(e)
    return conn

def criar_tabela(conn): #criando a tabela no banco de dados
    sql = """
        CREATE TABLE IF NOT EXISTS anyx3 (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            valor REAL NOT NULL DEFAULT 0.0,
            odometro INTEGER NOT NULL,
            intervalo_km INTEGER,
            categoria TEXT NOT NULL,
            item TEXT NOT NULL,
            data TEXT NOT NULL,
            observacao TEXT
        );
    """

    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        conn.commit()
        print("Tabela 'anyx3' criada com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao criar a tabela: {e}")   

def inserir_manutencao(conn, dados):
    sql = "INSERT INTO anyx3 (valor, odometro, intervalo_km, categoria, item, data, observacao) VALUES (?, ?, ?, ?, ?, ?, ?)"

    try:
        cursor = conn.cursor()
        cursor.execute(sql, dados)
        conn.commit()
        print("Registro inserido com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao inserir o registro: {e}")

def listar_manutencoes(conn):
    sql = "SELECT id, data, odometro, categoria, item, valor, observacao FROM anyx3 ORDER BY id ASC"

    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        linhas = cursor.fetchall()
        return linhas
    except sqlite3.Error as e:
        print(f"Erro ao listar os registros: {e}")
        return []

def atualizar_manutencao(conn, id, valor, odometro, observacao, intervalo_km, categoria, item, data):

    sql = """UPDATE anyx3 
    SET valor = ?, odometro = ?, observacao = ?, intervalo_km = ?, categoria = ?, item = ?, data = ? WHERE id = ?"""
    try:
        cursor = conn.cursor()
        cursor.execute(sql,  (valor, odometro, observacao, intervalo_km, categoria, item, data, id))
        conn.commit()
        print("Registro atualizado com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao atualizar o registro: {e}")

def excluir_manutencao(conn, id):
    sql = "DELETE FROM anyx3 WHERE id = ?"

    try:
        cursor = conn.cursor()
        cursor.execute(sql, (id,))
        conn.commit()
        print("Registro excluído com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao excluir o registro: {e}")

def buscar_manutencao_por_id(conn, registro_id):
    sql = "SELECT id, data, odometro, categoria, item, valor, observacao, intervalo_km FROM anyx3 WHERE id = ?"
    try:
        cursor = conn.cursor()
        cursor.execute(sql, (registro_id,))
        registro = cursor.fetchone()
        if registro is not None:
            print(registro)
            return registro
        else:
            print(f"Registro com ID {registro_id} não encontrado.")
            return None
    except sqlite3.Error as e:
        print(f"Erro ao buscar o registro: {e}")
        return None

if __name__ == "__main__":
    conn = get_connection()
    if conn is not None:
        criar_tabela(conn)
    #    registro = (45.0, 55000, 1000, "Manutenção", "Troca de óleo", "2026-12-03", "Óleo Shell 10w30")
    #    inserir_manutencao(conn, registro)
    #    atualizar_manutencao(conn, 2, 50.0, 59000, "Óleo Motul 10w40")
    #    excluir_manutencao(conn, 2)
        buscar_manutencao_por_id(conn, 3)
    #    listar_manutencoes(conn)
        conn.close()

    
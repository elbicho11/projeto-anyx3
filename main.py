import tkinter as tk
from anyx3py import get_connection, criar_tabela, inserir_manutencao, listar_manutencoes, atualizar_manutencao, excluir_manutencao, buscar_manutencao_por_id
from tkinter import ttk, messagebox


app = tk.Tk()
app.title("Anyx3")
app.geometry("750x750")  # Define a resolução da janela
titulo = tk.Label(app, text="Bem-vindo ao Anyx3!", font=("Arial", 16))
titulo.pack(pady=10)    

valor_label = tk.Label(app, text="Valor:")
valor_label.pack()
valor_entry = tk.Entry(app)
valor_entry.pack()

odometro_label = tk.Label(app, text="Odômetro:")
odometro_label.pack()
odometro_entry = tk.Entry(app)
odometro_entry.pack()

intervalo_km_label = tk.Label(app, text="Intervalo (km):")
intervalo_km_label.pack()  
intervalo_km_entry = tk.Entry(app)
intervalo_km_entry.pack()

categoria_label = tk.Label(app, text="Categoria:")
categoria_label.pack()
categoria_entry = tk.Entry(app)
categoria_entry.pack()

item_label = tk.Label(app, text="Item:")
item_label.pack()
item_entry = tk.Entry(app)
item_entry.pack()

data_label = tk.Label(app, text="Data (Dia/Mês/Ano):")
data_label.pack()
data_entry = tk.Entry(app)
data_entry.pack()

observacao_label = tk.Label(app, text="Observação:")
observacao_label.pack()
observacao_entry = tk.Entry(app)
observacao_entry.pack()

def salvar_formulario():
    try:
        valor = float(valor_entry.get().replace(",", "."))  # Substitui vírgula por ponto
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um valor válido para o campo 'Valor'.")
        return
    try:
        odometro = int(odometro_entry.get())
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira a quantidade atual de km do veículo.")
        return
    try:
        intervalo_km = int(intervalo_km_entry.get())
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira a quantidade de km para o próximo serviço.")
        return
    categoria = categoria_entry.get()
    item = item_entry.get()
    data = data_entry.get()
    observacao = observacao_entry.get()
    
    print(f"Valor: {valor}")
    print(f"Odômetro: {odometro}")
    print(f"Intervalo (km): {intervalo_km}")
    print(f"Categoria: {categoria}")
    print(f"Item: {item}")
    print(f"Data: {data}")
    print(f"Observação: {observacao}")

    dados = (valor, odometro, intervalo_km, categoria, item, data, observacao)
    conn = get_connection()
    criar_tabela(conn)
    inserir_manutencao(conn, dados)
    conn.close()
    listar_registros()  # Atualiza a lista de registros após salvar um novo


botao = tk.Button(app, text="Salvar", command=salvar_formulario)
botao.pack(pady=10)

def listar_registros():
    conn = get_connection()
    criar_tabela(conn)
    registros = listar_manutencoes(conn)
    conn.close()
    for linha in tabela.get_children():
        tabela.delete(linha)
    for registro in registros:
        tabela.insert("", "end", values=registro)

def excluir_registro():
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Por favor, selecione um registro para excluir.")
        return
    registro = tabela.item(selecionado[0])["values"][0]
    confirmacao_excluir = messagebox.askyesno("Confirmação", "Tem certeza que deseja excluir o registro selecionado?") 
    if not confirmacao_excluir:
        return
    conn = get_connection()
    excluir_manutencao(conn, registro)
    conn.close()
    listar_registros()  # Atualiza a lista de registros após excluir

botao_excluir = tk.Button(app, text="Excluir", command=excluir_registro)
botao_excluir.pack(pady=10)


def carregar_registro():
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Por favor, selecione um registro para carregar.")
        return
    registro_id = tabela.item(selecionado[0])["values"][0]
    conn = get_connection()
    registro = buscar_manutencao_por_id(conn, registro_id)
    conn.close()

    valor_entry.delete(0, tk.END)
    valor_entry.insert(0, registro[5]) # Valor

    odometro_entry.delete(0, tk.END)
    odometro_entry.insert(0, registro[2])  # Odômetro

    observacao_entry.delete(0, tk.END)
    observacao_entry.insert(0, registro[6])  # Observação

    intervalo_km_entry.delete(0, tk.END)
    intervalo_km_entry.insert(0, registro[7])  # Intervalo (km)

    categoria_entry.delete(0, tk.END)
    categoria_entry.insert(0, registro[3])  # Categoria

    item_entry.delete(0, tk.END)
    item_entry.insert(0, registro[4])  # Item

    data_entry.delete(0, tk.END)
    data_entry.insert(0, registro[1])  # Data

botao_editar = tk.Button(app, text="Editar", command=carregar_registro)
botao_editar.pack(pady=10)


def salvar_edicao():
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Por favor, selecione um registro.")
        return
    registro_id = tabela.item(selecionado[0])["values"][0]
    try:
        valor = float(valor_entry.get().replace(",", "."))  # Substitui vírgula por ponto
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um valor válido para o campo 'valor'.")
        return
    try:
        odometro = int(odometro_entry.get())
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um valor válido para o campo 'odômetro'.")
        return
    observacao = observacao_entry.get()
    intervalo_km = intervalo_km_entry.get()
    try:
        intervalo_km = int(intervalo_km)
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um valor válido para o campo 'intervalo (km)'.")
        return
    categoria = categoria_entry.get()  
    data = data_entry.get()
    item = item_entry.get()

    conn = get_connection()
    atualizar_manutencao(conn, registro_id, valor, odometro, observacao, intervalo_km, categoria, item, data)
    conn.close()
    listar_registros()  # Atualiza a lista de registros após salvar a edição

botao_salvar_edicao = tk.Button(app, text="Salvar Edição", command=salvar_edicao)
botao_salvar_edicao.pack(pady=10)


colunas = ("ID", "Data", "Odômetro", "Categoria", "Item", "Valor", "Observação")
tabela = ttk.Treeview(app, columns=colunas, show="headings")
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=100)  # Define a largura de cada tabela
tabela.pack(pady=10)





listar_registros()  # Chama a função para listar os registros ao iniciar o aplicativo
app.mainloop()
import tkinter as tk
from tkinter import ttk
from pathlib import Path
import json

arquivo_atual = Path(__file__).parent
armazem = arquivo_atual / "dados de produtos.json"

#================================================
#Configurações da janela do programa:
#================================================
janela = tk.Tk()
janela.title("Sistema de Produtos")
janela.columnconfigure(0, weight=1)
janela.rowconfigure(0, weight=1)

largura = 400
altura = 300

x = (janela.winfo_screenwidth() - largura) // 2 #centralizar a largura da janela 
y = (janela.winfo_screenheight() - altura) // 2 #centralizar a altura da janela

janela.geometry(f"{largura}x{altura}+{x}+{y}") #Configuração geral da janela.

#================================================
#Página principal:
#================================================
pagina_principal = tk.Frame(janela)
pagina_principal.pack()
pagina_principal.label = tk.Label(pagina_principal, text="Bem-vindo, escolha uma das opções:").pack()

class Produto: #Classe dos Objetos (Produtos)
    def __init__(self,nome,preco,quantidade): #Molde de características (Atributos):
        self.nome = nome
        self.preco = preco
        self.estoque = quantidade

class CarregarArmazem: #Classe que carrega os dados do arquivo geral.
    def abrir_arquivo():
        try:
            with open(armazem, "r", encoding="utf-8") as files:
                lista_produtos = json.load(files)
                return lista_produtos

        except (FileNotFoundError, json.JSONDecodeError):
            lista_produtos = []
            return lista_produtos
    
class Funcoes: #Respostas ao apertar cada botão da janela inicial.
    @staticmethod
    def dados_registro():
        pagina_principal.pack_forget()
        pagina_registro.pack()

    @staticmethod
    def estoque_produtos():
        pagina_principal.pack_forget()
        pagina_estoque.pack()

    def sair():
        janela.destroy()

#=========================== |Área dos botões| ===========================
botao_registrar = tk.Button(pagina_principal, text="Registrar Produto", command=Funcoes.dados_registro)
botao_registrar.pack()

botao_estoque = tk.Button(pagina_principal, text="Verificar o Estoque", command=Funcoes.estoque_produtos)
botao_estoque.pack()

botao_sair = tk.Button(pagina_principal, text="Sair do programa", command=Funcoes.sair)
botao_sair.pack()

#================================================
#Janela de registro de produtos.
#================================================

pagina_registro = tk.Frame(janela)
texto_de_registro = tk.Label(pagina_registro, text="Preencha os campos abaixo:").pack()

nome_texto = tk.Label(pagina_registro, text="Informe o nome do produto").pack()
nome_entrada = tk.Entry(pagina_registro)
nome_entrada.pack()

preco_texto = tk.Label(pagina_registro, text="Informe o preço do produto (apenas números)").pack()
preco_entrada = tk.Entry(pagina_registro)
preco_entrada.pack()

quantidade_texto = tk.Label(pagina_registro, text="Informe a quantidade de produtos que estarão disponíveis").pack()
quantidade_entrada = tk.Entry(pagina_registro)
quantidade_entrada.pack()

mensagem = tk.Label(text="")
mensagem.pack()
class Registrar:
    def criar_registro(): #Responsável por salvar o novo produto no estoque.
        nome = nome_entrada.get().strip().title()
        preco = preco_entrada.get().strip()
        quantidade = quantidade_entrada.get().strip()

        lista_produtos = CarregarArmazem.abrir_arquivo()

        produto_valido, mensagem_erro =  Validadores.validar_produto(nome, preco, quantidade, lista_produtos)
        if not produto_valido:
            mensagem["text"] = mensagem_erro
            nome_entrada.delete(0, tk.END)
            preco_entrada.delete(0, tk.END)
            return

        else:
            produto = Produto(nome, preco, quantidade).__dict__
            adicionar_produto_tabela = Registrar.tabela_produto(nome, preco, quantidade)

            lista_produtos.append(produto)

            with open(armazem, "w", encoding="utf-8") as files:
                json.dump(lista_produtos, files, ensure_ascii=False, indent=6)

            mensagem["text"] = "Operação bem sucessida."

            nome_entrada.delete(0, tk.END)
            preco_entrada.delete(0, tk.END)
            return

class Validadores: #Fazem a verificação do produto.
    @staticmethod
    def validar_produto(nome, preco, quantidade, lista_produtos): #Valida se o produto pode ou não ser cadastrado.
        produto_valido, mensagem_produto = Validadores.checar_produtos(nome, lista_produtos)
        if not produto_valido:
            return False, mensagem_produto

        preco_valido, mensagem_preco = Validadores.checar_preco(preco)
        if not preco_valido:
            return False, mensagem_preco

        quantidade_valida, mensagem_quantidade = Validadores.checar_quantidade(quantidade)
        if not quantidade_valida:
            return False, mensagem_quantidade

        return True, "Todas as informações foram verficadas!"

    @staticmethod
    def checar_produtos(nome, lista_produtos): #Verifica se existe um produto parecido no estoque por meio do nome.
        produto_existe = False 

        for produto in lista_produtos:
            if produto["nome"] == nome:
                produto_existe = True
                break

        if produto_existe:
            return False, "Já existe um produto com este nome."

        else:
            return True, "Produto pronto para registro!"
        
    @staticmethod
    def checar_quantidade(quantidade): #Verifica se foram informados apenas números ao informar a quantidade do produto.
        if not quantidade.isdigit():
            return False, "Digite apenas números."

        quantidade = int(quantidade)

        if quantidade <= 0:
            return False, "O valor deve ser acima de 0"

        return True, "Quantidade válida."

    @staticmethod
    def checar_preco(preco): #Verifica se foram informados apenas números ao informar o preço do produto.
        if not preco.isdigit():
            return False, "Digite apenas números."

        preco = int(preco)

        if preco <= 0:
            return False, "O valor deve ser acima de 0"

        return True, "Preço válido."

botao_salvar = tk.Button(pagina_registro, text="Salvar Produto", command=Registrar.criar_registro).pack()

#================================================
#Janela do menu de estoque dos produtos.
#================================================

pagina_estoque = tk.Frame(janela)
texto_de_estoque = tk.Label(pagina_registro, text="Deseja verficar qual das opções?:").pack()
class Estoques:
    def estoque_geral():
        pagina_estoque.pack_forget()
        pagina_estoque_geral.pack() #Criar isso depois

    def estoque_unitario():
        pagina_estoque.pack_forget()
        pagina_estoque_uni.pack() #Criar isso depois
        

botao_estoque_geral = tk.Button(pagina_estoque, text="Estoque geral", command=Estoques.estoque_geral)
botao_estoque_geral.pack()

botao_estoque_unit = tk.Button(pagina_estoque, text="Estoque unitário", command=Estoques.estoque_unitario)
botao_estoque_unit.pack()

#================================================
#Janela de estoque geral dos produtos.
#================================================
pagina_estoque_geral = tk.Frame(janela)
texto = tk.Label(pagina_estoque_geral,text="Produtos em estoque:").pack()

"""def tabela_produto(nome, preco, quantidade): 
        produto_registrado = [
            {"nome": nome, "quantidade": quantidade, "preco": preco}
        ]

        colunas = ("nome", "quantidade", "preco")
        tabela = ttk.Treeview(janela, columns=colunas, show="headings")

        tabela.heading("nome", text="Produto")
        tabela.heading("quantidade", text="Qtd.")
        tabela.heading("preco", text="Preço (R$)")

        tabela.column("nome", width=200)
        tabela.column("quantidade", width=80, anchor="center")
        tabela.column("preco", width=100, anchor="e")

        return tabela.insert("", tk.END, values=(nome, quantidade, preco))"""

#================================================
#Janela de estoque unitário dos produtos.
#================================================
pagina_estoque_uni = tk.Frame(janela)
texto = tk.Label(pagina_estoque_uni, text="Preencha os campos abaixo:").pack()

nome_texto = tk.Label(pagina_estoque_uni, text="Informe o nome do produto").pack()
nome_entrada = tk.Entry(pagina_estoque_uni)
nome_entrada.pack()

preco_texto = tk.Label(pagina_estoque, text="Informe o preço do produto (apenas números)").pack()
preco_entrada = tk.Entry(pagina_estoque_uni)
preco_entrada.pack()

mensagem = tk.Label(text="")
mensagem.pack()

def estoque():
    nome = nome_entrada.get().strip().title()
    preco = preco_entrada.get().strip()
    lista_produtos = CarregarArmazem.abrir_arquivo()

    for produto in lista_produtos:
        if nome == nome and preco == preco:
            pass

botao = tk.Button(pagina_estoque_uni, text="Buscar", command=estoque)
janela.mainloop()
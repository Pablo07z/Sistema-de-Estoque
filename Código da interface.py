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

class BuscarProduto: #Classe que busca os produtos no arquivo geral.
    def buscar_produto(nome, preco):
        lista_produtos = CarregarArmazem.abrir_arquivo()  #Implementar essa lista como argumento desde a chamada da função.

        for produto in lista_produtos:
            if nome == produto["nome"] and preco == str(produto["preco"]):
                return produto

        return None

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

#=========================== |Área dos botões do menu principal| ===========================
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

mensagem_validacao = tk.Label(pagina_registro, text="", fg="red")
mensagem_validacao.pack(side=tk.BOTTOM)

class Registrar:
    def criar_registro(): #Responsável por salvar o novo produto no estoque.
        nome = nome_entrada.get().strip().title()
        preco = preco_entrada.get().strip()
        quantidade = quantidade_entrada.get().strip()

        lista_produtos = CarregarArmazem.abrir_arquivo()

        produto_valido, mensagem_erro =  Validadores.validar_produto(nome, preco, quantidade, lista_produtos)
        if not produto_valido:
            mensagem_validacao["text"] = mensagem_erro
            nome_entrada.delete(0, tk.END)
            preco_entrada.delete(0, tk.END)
            quantidade_entrada.delete(0, tk.END)
            return

        produto = Produto(nome, preco, quantidade).__dict__

        lista_produtos.append(produto)

        with open(armazem, "w", encoding="utf-8") as files:
            json.dump(lista_produtos, files, ensure_ascii=False, indent=6)

        mensagem_validacao["text"] = "Operação bem sucessida."

        nome_entrada.delete(0, tk.END)
        preco_entrada.delete(0, tk.END)
        quantidade_entrada.delete(0, tk.END)
            
class Validadores: #Fazem a verificação dos dados informados para checar se os dados estão de acordo com os requisitos de registro..
    @staticmethod
    def validar_produto(nome, preco, quantidade, lista_produtos): #Valida se o produto pode ou não ser cadastrado.
        produto_valido, mensagem_produto = Validadores.checar_existencia_produtos(nome, lista_produtos)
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
    def checar_existencia_produtos(nome, lista_produtos): #Verifica se existe um produto parecido no estoque por meio do nome.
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
    def checar_nome(nome): #Verificar se o nome do produto foi inserido.
        if nome == "":
            return False, "Digite o nome do produto."
        
    @staticmethod
    def checar_quantidade(quantidade): #Verifica se foram informados apenas números ao informar a quantidade do produto.
        if quantidade == "":
            return False, "Digite um valor."

        if not quantidade.isdigit():
            return False, "Digite apenas números."
        
        quantidade = float(quantidade)

        if quantidade <= 0:
            return False, "O valor deve ser acima de 0"

        return True, "Quantidade válida."

    @staticmethod
    def checar_preco(preco): #Verifica se foram informados apenas números ao informar o preço do produto.
        if preco == "":
            return False, "Digite um valor."
        
        if not preco.isdigit():
            return False, "Digite apenas números."

        preco = float(preco)

        if preco <= 0:
            return False, "O valor deve ser acima de 0"

        return True, "Preço válido."

botao_salvar = tk.Button(pagina_registro, text="Salvar Produto", command=Registrar.criar_registro)
botao_salvar.pack()

#================================================
#Janela do menu de estoque dos produtos.
#================================================
pagina_estoque = tk.Frame(janela)

texto_de_estoque = tk.Label(pagina_estoque, text="Deseja verficar qual das opções?")
texto_de_estoque.pack()

class Estoques:
    def estoque_geral():
        pagina_estoque.pack_forget()
        """pagina_estoque_geral.pack() #Criar isso agora, depois terminar a função de estoque unitário."""

    def estoque_unitario():
        pagina_estoque.pack_forget()
        """pagina_estoque_uni.pack() #Criar isso depois de terminar a função de estoque geral."""

botao_estoque_geral = tk.Button(pagina_estoque, text="Estoque geral", command=Estoques.estoque_geral)
botao_estoque_geral.pack()

botao_estoque_unit = tk.Button(pagina_estoque, text="Estoque unitário", command=Estoques.estoque_unitario)
botao_estoque_unit.pack()

#================================================
#Janela de estoque geral dos produtos.
#================================================
pagina_estoque_geral = tk.Frame(janela)
texto = tk.Label(pagina_estoque_geral,text="Produtos em estoque:").pack()

texto_estoque_geral = tk.Label(pagina_estoque_geral, text="Informe o nome do produto e seu preço.").pack()

nome_geral_produto_estoque = tk.Label(pagina_estoque_geral, text="Nome do produto:").pack()
nome_geral_produto_entrada = tk.Entry(pagina_estoque_geral)
nome_geral_produto_entrada.pack()

preco_geral_produto_estoque = tk.Label(pagina_estoque_geral, text="Preço do Produto:").pack()
preco_geral_produto_entrada = tk.Entry(pagina_estoque_geral)
preco_geral_produto_entrada.pack()

"""def buscar_produtos():
    nome = nome_geral_produto_entrada.get().strip().title()
    preco = preco_geral_produto_entrada.get().strip()

    produto_encontrado = BuscarProduto.buscar_produto(nome, preco)

    if produto_encontrado:
        #mensagem["text"] = f"Produto encontrado: {produto_encontrado['nome']}, Preço: {produto_encontrado['preco']}, Estoque: {produto_encontrado['estoque']}"
        pagina_estoque_geral.pack_forget()
        mostrar_produto.pack()

    else:
        mensagem["text"] = "Produto não encontrado."

botao_buscar_produtos = tk.Button(pagina_estoque_geral, text="Buscar", command=buscar_produtos)
botao_buscar_produtos.pack()

mostrar_produto = tk.Frame(janela)
nome = tk.Label(mostrar_produto, text="Nome do produto:").pack()"""







#Implementar essa parte depois.

"""#================================================
#Janela de estoque unitário dos produtos.
#================================================
pagina_estoque_uni = tk.Frame(janela)
texto = tk.Label(pagina_estoque_uni, text="Preencha os campos abaixo:").pack()

nome_texto = tk.Label(pagina_estoque_uni, text="Informe o nome do produto").pack()
buscar_nome_entrada = tk.Entry(pagina_estoque_uni)
buscar_nome_entrada.pack()

preco_texto = tk.Label(pagina_estoque_uni, text="Informe o preço do produto (apenas números)").pack()
buscar_preco_entrada = tk.Entry(pagina_estoque_uni)
buscar_preco_entrada.pack()

mensagem = tk.Label(text="")
mensagem.pack()

def estoque():
    nome = buscar_nome_entrada.get().strip().title()
    preco = buscar_preco_entrada.get().strip()
    lista_produtos = CarregarArmazem.abrir_arquivo()

    for produto in lista_produtos:
        if nome == produto["nome"] and preco == str(produto["preco"]):
            pass

botao = tk.Button(pagina_estoque_uni, text="Buscar", command=estoque)

def tabela_produto(nome, preco, quantidade): 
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
janela.mainloop()
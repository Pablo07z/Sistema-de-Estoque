import tkinter as tk
import math
from tkinter import ttk
from pathlib import Path
import json

arquivo_atual = Path(__file__).parent
armazem = arquivo_atual / "dados de produtos.json"

## Editar a função de estoque unitário.
## Terminar de implementar o local certo das funções de estoque;
## Ajustar o parâmetro da lista de produdutos na função de busca de produtos (para os estoques.);
## Criar a função de estoque unitário;
## Criar a função de tabela para exibir os produtos;
## Mandar o projeto para o GitHub;
## Transformar o projeto em um executável (.exe) para rodar em qualquer computador sem precisar do Python instalado.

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
        self.quantidade = quantidade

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
    def precurar_produto_estoque(nome, preco_conv):
        lista_produtos = CarregarArmazem.abrir_arquivo()  #Implementar essa lista como argumento desde a chamada da função.

        for produto in lista_produtos:
            if nome == produto["nome"] and preco_conv == (produto["preco"]):
                return produto, "Produto encontrado"

            else:
                None, "Produto não encontrado"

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

        produto_valido, mensagem_erro, preco_conv, quantidade_conv = Validadores.validar_produto(nome, preco, quantidade, lista_produtos)
        if not produto_valido:
            mensagem_validacao["text"] = mensagem_erro
            return

        produto = Produto(nome, preco_conv, quantidade_conv).__dict__

        lista_produtos.append(produto)

        with open(armazem, "w", encoding="utf-8") as files:
            json.dump(lista_produtos, files, ensure_ascii=False, indent=6)

        mensagem_validacao.configure(text="Operação bem sucessida.", fg="green")

        nome_entrada.delete(0, tk.END)
        preco_entrada.delete(0, tk.END)
        quantidade_entrada.delete(0, tk.END)
            
class Validadores: #Fazem a verificação dos dados informados para checar se os dados estão de acordo com os requisitos de registro..
    @staticmethod
    def validar_produto(nome, preco, quantidade, lista_produtos): #Valida se o produto pode ou não ser cadastrado.
        nome_valido, mensagem_nome, _ = Validadores.checar_nome(nome)
        if not nome_valido:
            return False, mensagem_nome, None, None

        produto_valido, mensagem_produto = Validadores.checar_existencia_produtos(nome, lista_produtos)
        if not produto_valido:
            return False, mensagem_produto, None, None

        preco_valido, mensagem_preco, preco_conv = Validadores.checar_preco(preco)
        if not preco_valido:
            return False, mensagem_preco, None, None

        quantidade_valida, mensagem_quantidade, quantidade_conv = Validadores.checar_quantidade(quantidade)
        if not quantidade_valida:
            return False, mensagem_quantidade, None, None

        return True, "Todas as informações foram verificadas!", preco_conv, quantidade_conv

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
            return False, "Digite o nome do produto.", None

        else:
            return True, "Nome válido.", None
        
    @staticmethod
    def checar_preco(preco): #Verifica se foram informados apenas números ao informar o preço do produto.
        if preco == "":
            return False, "Digite um valor no preço.", None

        preco_conv = preco.replace(",", ".")  # Substitui vírgula por ponto para permitir números decimais.

        try:
            preco_conv = float(preco_conv)

        except ValueError:
            return False, "Digite apenas números no preço.", None

        if not math.isfinite(preco_conv):
            return False, "Digite apenas números no preço.", None

        if preco_conv <= 0:
            return False, "O valor deve ser acima de 0", None

        return True, "Preço válido.", preco_conv

    @staticmethod
    def checar_quantidade(quantidade): #Verifica se foram informados apenas números ao informar a quantidade do produto.
        if quantidade == "":
            return False, "Digite um valor na quantidade.", None

        quantidade_conv = quantidade.replace(",", ".")  # Substitui vírgula por ponto para permitir números decimais

        try:
            quantidade_conv = float(quantidade_conv)

        except ValueError:
            return False, "Digite apenas números na quantidade.", None

        if not math.isfinite(quantidade_conv):
            return False, "Digite apenas números na quantidade.", None

        if quantidade_conv <= 0:
            return False, "O valor deve ser acima de 0", None

        return True, "Quantidade válida.", quantidade_conv

botao_salvar = tk.Button(pagina_registro, text="Salvar Produto", command=Registrar.criar_registro)
botao_salvar.pack()

botao_voltar = tk.Button(pagina_registro, text="Voltar para o menu principal", command=lambda: [pagina_registro.pack_forget(), pagina_principal.pack()])
botao_voltar.pack()

#================================================
#Janela do menu de estoque dos produtos.
#================================================
pagina_estoque = tk.Frame(janela)

texto_de_estoque = tk.Label(pagina_estoque, text="Deseja verficar qual das opções?")
texto_de_estoque.pack()

class Estoques:
    def estoque_geral():
        pagina_estoque.pack_forget()
        pagina_estoque_geral.pack() #Criar isso agora, depois terminar a função de estoque unitário.

    def estoque_unitario():
        pagina_estoque.pack_forget()
        pagina_estoque_uni.pack()

botao_estoque_geral = tk.Button(pagina_estoque, text="Estoque geral", command=Estoques.estoque_geral)
botao_estoque_geral.pack()

botao_estoque_unit = tk.Button(pagina_estoque, text="Estoque unitário", command=Estoques.estoque_unitario)
botao_estoque_unit.pack()

botao_voltar = tk.Button(pagina_estoque, text="Voltar ao menu principal", command=lambda: [pagina_estoque.pack_forget(), pagina_principal.pack()]).pack()

#================================================
#Janela de estoque geral dos produtos.
#================================================
pagina_estoque_geral = tk.Frame(janela)
texto = tk.Label(pagina_estoque_geral,text="Produtos em estoque:").pack()

lista_de_produtos = CarregarArmazem.abrir_arquivo()

for produto in lista_de_produtos: 
    nome_do_produto = tk.Label(pagina_estoque_geral, text=f" Nome: {produto['nome']}").pack()
    preco_do_produto = tk.Label(pagina_estoque_geral, text=f" Preço: R$ {produto['preco']:.2f}").pack()
    quantidade_do_produto = tk.Label(pagina_estoque_geral, text=f" Quantidade: {produto['quantidade']}").pack()

#================================================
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

mensagem_estoque_uni = tk.Label(pagina_estoque_uni, text="", fg="red")
mensagem_estoque_uni.pack(side=tk.BOTTOM)

def estoque():
    nome = buscar_nome_entrada.get().strip().title()
    preco = buscar_preco_entrada.get().strip()

    nome_valido, mensagem_erro, preco_conv = Validadores.checar_nome(nome)
    if not nome_valido:
        mensagem_estoque_uni["text"] = mensagem_erro
        return

    preco_valido, mensagem_erro, preco_conv  = Validadores.checar_preco(preco)
    if not preco_valido:
        mensagem_estoque_uni["text"] = mensagem_erro
        return

    produto_encontrado, mensagem_de_busca = BuscarProduto.precurar_produto_estoque(nome, preco_conv)
    if not produto_encontrado:
        mensagem_estoque_uni["text"] = mensagem_de_busca
        return
    
    else:
        tk.Label(pagina_estoque_uni, text=f"Nome: {produto["nome"]}").pack()
        tk.Label(pagina_estoque_uni, text=f"Preço: R$ {produto["preco"]:.2f}").pack()

botao = tk.Button(pagina_estoque_uni, text="Buscar", command=estoque).pack()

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

        return tabela.insert("", tk.END, values=(nome, quantidade, preco))
        
        nome = nome_geral_produto_entrada.get().strip().title()
        preco = preco_geral_produto_entrada.get().strip()
    
        lista_de_produtos = BuscarProduto.buscar_produto(nome, preco)
        validar_produto = Validadores.validar_produto(nome, preco, "1", CarregarArmazem.abrir_arquivo()) # Adicionei "1" como quantidade fictícia para validação 
    
        if lista_de_produtos:
            mensagem_estoque_geral["text"] = f"Produto encontrado:"
            Nome: {lista_de_produtos['nome']}
            Preço: {lista_de_produtos['preco']} 
            Quantidade: {lista_de_produtos['estoque']}
            
            pagina_estoque_geral.pack_forget()
            mostrar_produto.pack()
    
        else:
            mensagem_estoque_geral["text"] = "Produto não encontrado."""
        
janela.mainloop()
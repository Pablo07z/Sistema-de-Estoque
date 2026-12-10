import tkinter as tk
import math
from tkinter import ttk
from pathlib import Path
import json

arquivo_atual = Path(__file__).parent
armazem = arquivo_atual / "dados de produtos.json"

## Mandar o projeto para o GitHub;
## Transformar o projeto em um executável (.exe) para rodar em qualquer computador sem precisar do Python instalado.

#==============================================================================================
#Configurações da janela do programa:
#==============================================================================================
janela = tk.Tk()
janela.title("Sistema de Produtos")
janela.columnconfigure(0, weight=1)
janela.rowconfigure(0, weight=1)

largura = 400
altura = 300

x = (janela.winfo_screenwidth() - largura) // 2 #centralizar a largura da janela 
y = (janela.winfo_screenheight() - altura) // 2 #centralizar a altura da janela

janela.geometry(f"{largura}x{altura}+{x}+{y}") #Configuração geral da janela.

#==============================================================================================
#Área das classes:
#==============================================================================================
class Produto: #Classe dos Objetos (Produtos)
    def __init__(self,nome,preco,quantidade): #Molde de características (Atributos):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

class ManipularArquivo: #Classe que carrega os dados do arquivo geral.
    @staticmethod
    def carregar_arquivo():
        try:
            with open(armazem, "r", encoding="utf-8") as files:
                lista_produtos = json.load(files)
                return lista_produtos

        except (FileNotFoundError, json.JSONDecodeError):
            lista_produtos = []
            return lista_produtos

    @staticmethod
    def procurar_produto_estoque(nome, preco_conv):
        lista_produtos = ManipularArquivo.carregar_arquivo()

        for produto in lista_produtos:
            if nome == produto["nome"] and preco_conv == (produto["preco"]):
                return True, "Produto encontrado", produto
                
        return False, "Produto não encontrado", None

class Mensagens: #Classe responsável por mostrar mensagens na tela.]
    dict_id = {} # fora de qualquer função // responsável por guardar os IDs de cada label depois do after.
    
    @staticmethod
    def mensagem_config(label,texto,cor,tempo=3000): 
        prot_antigo = Mensagens.dict_id.get(label)  # procura o ID antigo (None se não existir)

        if prot_antigo is not None: # Verifica se existe algum ID antigo, se existir, cancela ele.
            label.after_cancel(prot_antigo)

        label.configure(text=texto, fg=cor) # Configura o texto que vai ser mostrado na tela
        mensagem_id = label.after(tempo, lambda:label.configure(text=""))  # Grava o ID e programa o timer, para depois deixar o "text" vazio.
        Mensagens.dict_id[label] = mensagem_id

class Registrar:
    @staticmethod
    def validacao(): #Responsável por salvar o novo produto no estoque.
        nome = nome_entrada.get().strip().title()
        preco = preco_entrada.get().strip()
        quantidade = quantidade_entrada.get().strip()

        lista_produtos = ManipularArquivo.carregar_arquivo()

        produto_valido, mensagem_erro, preco_conv, quantidade_conv = Validadores.validar_produto(nome, preco, quantidade, lista_produtos)
        if not produto_valido:
            Mensagens.mensagem_config(mensagem_validacao, mensagem_erro, "red")
            return

        Registrar.registrar_produto(nome,preco_conv,quantidade_conv, lista_produtos)

    @staticmethod
    def registrar_produto(nome,preco_conv,quantidade_conv,lista_produtos):
        produto = Produto(nome, preco_conv, quantidade_conv).__dict__

        lista_produtos.append(produto)

        with open(armazem, "w", encoding="utf-8") as files:
            json.dump(lista_produtos, files, ensure_ascii=False, indent=6)

        Mensagens.mensagem_config(mensagem_validacao, "Operação bem sucessida.", "green")

        nome_entrada.delete(0, tk.END)
        preco_entrada.delete(0, tk.END)
        quantidade_entrada.delete(0, tk.END)

class BuscarProduto: #Classe responsável por buscar produtos no estoque.
    @staticmethod
    def entradas_busca():
        nome = buscar_nome_entrada.get().strip().title()
        preco = buscar_preco_entrada.get().strip()

        nome_valido, mensagem_nome = Validadores.checar_nome(nome)
        if not nome_valido:
            Mensagens.mensagem_config(mensagem_buscar_produto,mensagem_nome,"red")
            return

        preco_valido, mensagem_preco, preco_conv = Validadores.checar_preco(preco)
        if not preco_valido:
            Mensagens.mensagem_config(mensagem_buscar_produto,mensagem_preco,"red") 
            return 
    
        BuscarProduto.fazer_busca(nome,preco_conv)

    resultado_busca = None
    @staticmethod
    def fazer_busca(nome,preco_conv):
        produto_encontrado, mensagem, produto = ManipularArquivo.procurar_produto_estoque(nome,preco_conv)
        if produto_encontrado is False:
            Mensagens.mensagem_config(mensagem_buscar_produto,mensagem,"red")
            tabela_busca.limpar()
            BuscarProduto.resultado_busca = None
            botao_remover_produto.config(state=tk.DISABLED)
            return

        else:
            BuscarProduto.resultado_busca = produto
            tabela_busca.carregar([produto])
            botao_remover_produto.config(state=tk.NORMAL)

    @staticmethod
    def remover_produto():
        if BuscarProduto.resultado_busca is None:
            Mensagens.mensagem_config(mensagem_buscar_produto,"Nenhum produto selecionado para remoção.","red")
            return

        produto_encontrado, mensagem, produto = ManipularArquivo.procurar_produto_estoque(BuscarProduto.resultado_busca["nome"], BuscarProduto.resultado_busca["preco"])
        if produto_encontrado is False:
            Mensagens.mensagem_config(mensagem_buscar_produto,"Produto alterado. Confira no Estoque Geral (Atualizar)","red")
            tabela_busca.limpar()
            BuscarProduto.resultado_busca = None
            botao_remover_produto.config(state=tk.DISABLED)
            return

        lista_produtos = ManipularArquivo.carregar_arquivo()
        lista_produtos.remove(produto)

        with open(armazem, "w", encoding="utf-8") as files:
            json.dump(lista_produtos, files, ensure_ascii=False, indent=6)

        Mensagens.mensagem_config(mensagem_buscar_produto,"Produto removido com sucesso.","green")
        tabela_busca.limpar()
        BuscarProduto.resultado_busca = None
        botao_remover_produto.config(state=tk.DISABLED)
                                         
class Validadores: #Fazem a verificação dos dados informados para checar se os dados estão de acordo com os requisitos de registro..
    @staticmethod
    def validar_produto(nome, preco, quantidade, lista_produtos): #Valida se o produto pode ou não ser cadastrado.
        nome_valido, mensagem_nome = Validadores.checar_nome(nome)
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
            return False, "Digite o nome do produto."

        else:
            return True, "Nome válido."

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

class Tabela: ## Inserir a Classe de tabela e as funções dela aqui.
    def __init__(self, master, height=10): 
        colunas = ("nome", "preco", "quantidade")
        self.tabela = ttk.Treeview(master, columns=colunas, show="headings", height=height)

        self.tabela.heading("nome", text="Produto")
        self.tabela.heading("preco", text="Preço (R$)")
        self.tabela.heading("quantidade", text="Qtd.")

        self.tabela.column("nome", width=200, anchor="center")
        self.tabela.column("preco", width=100, anchor="center")
        self.tabela.column("quantidade", width=80, anchor="center")

        self.tabela.pack(fill="both", expand=True)

    def limpar(self):
        self.tabela.delete(*self.tabela.get_children())

    def adicionar_produto(self, nome, preco, quantidade):
        self.tabela.insert("", tk.END, values=(nome, preco, quantidade))

    def carregar(self, produtos):
        self.limpar()
        for p in produtos:
            self.adicionar_produto(p["nome"],p["preco"],p["quantidade"])

#==============================================================================================
#Página principal:
#==============================================================================================
pagina_principal = tk.Frame(janela)
pagina_principal.pack()
pagina_principal.label = tk.Label(pagina_principal, text="Bem-vindo, escolha uma das opções:").pack()
botao_registrar = tk.Button(pagina_principal, text="Registrar Produto", command=lambda: [pagina_principal.pack_forget(), pagina_registro.pack()])
botao_registrar.pack()

botao_estoque = tk.Button(pagina_principal, text="Verificar o Estoque", command=lambda: [pagina_principal.pack_forget(), pagina_estoque.pack()])
botao_estoque.pack()

botao_sair = tk.Button(pagina_principal, text="Sair", command=lambda: [pagina_registro.pack_forget(), janela.destroy()])
botao_sair.pack()

#==============================================================================================
#Janela de registro de produtos.
#==============================================================================================
pagina_registro = tk.Frame(janela)
texto_de_registro = tk.Label(pagina_registro, text="Preencha os campos abaixo:").pack()

mensagem_validacao = tk.Label(pagina_registro, text="")      #Label de Registro.
mensagem_validacao.pack(side=tk.BOTTOM)

nome_texto = tk.Label(pagina_registro, text="Informe o nome do produto").pack()
nome_entrada = tk.Entry(pagina_registro)
nome_entrada.pack()

preco_texto = tk.Label(pagina_registro, text="Informe o preço do produto (apenas números)").pack()
preco_entrada = tk.Entry(pagina_registro)
preco_entrada.pack()

quantidade_texto = tk.Label(pagina_registro, text="Informe a quantidade de produtos que estarão disponíveis").pack()
quantidade_entrada = tk.Entry(pagina_registro)
quantidade_entrada.pack()

botao_salvar = tk.Button(pagina_registro, text="Salvar Produto", command=Registrar.validacao)
botao_salvar.pack()

botao_voltar = tk.Button(pagina_registro, text="Voltar", command=lambda: [pagina_registro.pack_forget(), pagina_principal.pack()])
botao_voltar.pack()

#==============================================================================================
#Janela do menu de estoque dos produtos - Estoque Geral e Estoque Unitário.
#==============================================================================================
pagina_estoque = tk.Frame(janela)

texto_de_estoque = tk.Label(pagina_estoque, text="Deseja verficar qual das opções?")
texto_de_estoque.pack()

botao_estoque_geral = tk.Button(pagina_estoque, text="Estoque geral", command=lambda: [pagina_estoque.pack_forget(), pagina_estoque_geral.pack()]).pack()
botao_buscar_produto = tk.Button(pagina_estoque, text="Buscar Produto", command=lambda: [pagina_estoque.pack_forget(), pagina_buscar_produto.pack()]).pack()
botao_voltar = tk.Button(pagina_estoque, text="Voltar", command=lambda: [pagina_estoque.pack_forget(), pagina_principal.pack()]).pack()

#==============================================================================================
#Janela de estoque geral dos produtos.
#==============================================================================================
pagina_estoque_geral = tk.Frame(janela)
texto_estoque_geral = tk.Label(pagina_estoque_geral, text="Produtos em estoque:")
texto_estoque_geral.pack()
tabela_estoque = Tabela(pagina_estoque_geral)

def atualizar_armazem():
    lista_produtos = ManipularArquivo.carregar_arquivo()
    tabela_estoque.carregar(lista_produtos)

atualizar_armazem()

tk.Button(pagina_estoque_geral, text="Atualizar armazem", command=atualizar_armazem).pack(pady=0)
tk.Button(pagina_estoque_geral, text="Voltar", command=lambda: [pagina_estoque_geral.pack_forget(), pagina_estoque.pack()]).pack(pady=5)

#==============================================================================================
#Janela de busca dos produtos.
#==============================================================================================
pagina_buscar_produto = tk.Frame(janela)
texto = tk.Label(pagina_buscar_produto, text="Preencha os campos abaixo:").pack()

nome_texto = tk.Label(pagina_buscar_produto, text="Informe o nome do produto").pack()
buscar_nome_entrada = tk.Entry(pagina_buscar_produto)
buscar_nome_entrada.pack()

preco_texto = tk.Label(pagina_buscar_produto, text="Informe o preço do produto (apenas números)").pack()
buscar_preco_entrada = tk.Entry(pagina_buscar_produto)
buscar_preco_entrada.pack()

mensagem_buscar_produto = tk.Label(pagina_buscar_produto, text="")
mensagem_buscar_produto.pack()

#==============================================================================================
#Janela dos botões / posicionamento:
#==============================================================================================
linha = tk.Frame(pagina_buscar_produto)
linha.pack()

botao_procurar_produto = tk.Button(linha, text="Buscar", command=BuscarProduto.entradas_busca)
botao_procurar_produto.pack(side="left")

botao_remover_produto = tk.Button(linha, text="Remover", state=tk.DISABLED, command=BuscarProduto.remover_produto)
botao_remover_produto.pack()

botao_voltar = tk.Button(pagina_buscar_produto, text="Voltar", command=lambda: [pagina_buscar_produto.pack_forget(), pagina_estoque.pack()])
botao_voltar.pack(side=tk.BOTTOM)

tabela_busca = Tabela(pagina_buscar_produto, 2)

janela.mainloop()
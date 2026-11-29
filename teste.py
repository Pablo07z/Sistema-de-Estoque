import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Exemplo")

protocolos = {}              # fora de qualquer função

def anotar(cliente, numero):
    antigo = protocolos.get(cliente)    # procura o número antigo (None se não existir)
    print("antigo:", antigo)
    protocolos[cliente] = numero        # troca pelo novo

anotar("Ana", 7)    # antigo: None
anotar("Ana", 9)    # antigo: 7

janela.mainloop()

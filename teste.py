import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Exemplo")

dict_id = {} # fora de qualquer função // responsável por guardar os IDs de cada label depois do after.
def mensagem_config(label,texto,cor,tempo=5000):
    prot_antigo = dict_id.get(label)  # procura o ID antigo (None se não existir)

    if prot_antigo is not None: # Verifica se existe algum ID antigo, se existir, cancela ele.
        label.after_cancel(prot_antigo)

    label.configure(text=texto, fg=cor) # Configura o texto que vai ser mostrado na tela
    mensagem_id = label.after(tempo, lambda:label.configure(text=""))  # Grava o ID e programa o timer, para depois deixar o "text" vazio.
    dict_id[label] = mensagem_id

label = tk.Label(janela, text="") # Label é criado fora da função.
label.pack()

tk.Button(janela, text='Azul', command=lambda: mensagem_config(label,"Azul","blue")).pack()
tk.Button(janela, text="vermelho", command=lambda: mensagem_config(label,"Vermelho","red")).pack()

janela.mainloop()


#Implementar isso no programa.
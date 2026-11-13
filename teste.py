import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title("Exemplo")

for nome in ["A", "B", "C"]:
    tk.Button(janela, text=nome, command=lambda n=nome: print(n)).pack()

janela.mainloop()

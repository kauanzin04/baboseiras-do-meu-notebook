import tkinter as tk

janela = tk.Tk()
janela.title("eu n sei")
janela.geometry ("400x300")

label = tk.Label(janela, text= "imforme os dados:", font= ("Arial", 16))
label.pack()



janela.mainloop()
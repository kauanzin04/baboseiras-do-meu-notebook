import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

class MerlinCerebro:
    def __init__(self):
        self.data = {'inbox': [], 'gtd': [], 'para': [], 'notas': []}
        self.load_data()

    def load_data(self):
        try:
            with open('merlin_cerebro.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        except: pass

    def save_data(self):
        with open('merlin_cerebro.json', 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2)

class DashboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Merlin | Dashboard Segundo Cérebro")
        self.root.geometry("1100x750")
        self.root.configure(bg='#161616')
        self.cerebro = MerlinCerebro()
        
        # Configuração de estilo minimalista
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estrutura de grid 2x2
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()

    def create_widgets(self):
        # 1. INBOX (Captura)
        self.inbox_frame = self.create_block(0, 0, "📥 INBOX (Captura Rápida)")
        self.inbox_text = tk.Text(self.inbox_frame, bg='#1f1f1f', fg='white', bd=0, height=5)
        self.inbox_text.pack(fill=tk.X, padx=5, pady=5)
        tk.Button(self.inbox_frame, text="Salvar Captura", command=self.save_inbox, bg='#333', fg='cyan').pack()

        # 2. GTD (Tarefas)
        self.gtd_frame = self.create_block(0, 1, "✅ GTD (Próximas Ações)")
        self.gtd_list = tk.Listbox(self.gtd_frame, bg='#1f1f1f', fg='#ffff00', bd=0)
        self.gtd_list.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # 3. PARA (Organização)
        self.para_frame = self.create_block(1, 0, "📂 PARA (Projetos/Áreas)")
        tk.Label(self.para_frame, text="• Projeto Merlin: Em execução\n• Estudos: 3 áreas ativas\n• Arquivo: 12 itens", 
                 bg='#1f1f1f', fg='#e0e0e0', justify='left').pack(anchor='w', padx=10, pady=10)

        # 4. DESTILADOS (Notas)
        self.dest_frame = self.create_block(1, 1, "💎 DESTILADOS (Notas)")
        tk.Text(self.dest_frame, bg='#1f1f1f', fg='#00ff00', bd=0).pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def create_block(self, row, col, title):
        frame = tk.LabelFrame(self.root, text=f" {title} ", font=('Segoe UI', 10, 'bold'), 
                              bg='#1f1f1f', fg='#00ffff', bd=0, highlightthickness=1, highlightbackground='#333')
        frame.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
        return frame

    def save_inbox(self):
        txt = self.inbox_text.get(1.0, tk.END).strip()
        if txt:
            self.cerebro.data['inbox'].append({'data': datetime.now().isoformat(), 'txt': txt})
            self.cerebro.save_data()
            self.inbox_text.delete(1.0, tk.END)
            messagebox.showinfo("Sucesso", "Capturado na sinapse!")

if __name__ == "__main__":
    root = tk.Tk()
    app = DashboardApp(root)
    root.mainloop()
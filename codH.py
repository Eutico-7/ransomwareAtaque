


import tkinter as tk
from tkinter import messagebox
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken


class SimulacaoRansomware:
    def __init__(self, root):
        self.root = root
        self.root.title("SIMULACAO EDUCACIONAL - Arquivos de teste")
        self.root.geometry("900x600")
        self.root.configure(bg="#111111")

        tk.Label(
            root,
            text="SIMULACAO SEGURA DE BLOQUEIO E DESBLOQUEIO",
            font=("Arial", 24, "bold"),
            fg="red",
            bg="#111111"
        ).pack(pady=20)

        tk.Label(
            root,
            text="Somente os arquivos nesta pasta de demonstração serão alterados:",
            font=("Arial", 12),
            fg="white",
            bg="#111111"
        ).pack()

        self.pasta_teste = Path(__file__).resolve().parent / "arquivos_teste"
        tk.Label(
            root,
            text=str(self.pasta_teste),
            font=("Consolas", 10),
            fg="#77ccff",
            bg="#111111"
        ).pack(pady=5)

        self.status = tk.Label(
            root,
            text="Estado: Preparado",
            font=("Arial", 18),
            fg="white",
            bg="#111111"
        )
        self.status.pack(pady=10)

        self.log = tk.Text(root, height=13, width=90, bg="black", fg="lime")
        self.log.pack(pady=10)

        botoes = tk.Frame(root, bg="#111111")
        botoes.pack(pady=5)

        tk.Button(
            botoes,
            text="Criar chave e arquivo de teste",
            command=self.criar_teste,
            bg="#4444aa",
            fg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            botoes,
            text="Bloquear arquivo de teste",
            command=self.bloquear,
            bg="red",
            fg="white",
            font=("Arial", 12)
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            botoes,
            text="Desbloquear arquivo de teste",
            command=self.desbloquear,
            bg="green",
            fg="white",
            font=("Arial", 12)
        ).grid(row=0, column=2, padx=5)

        tk.Label(
            root,
            text="Chave para desbloqueio:",
            fg="white",
            bg="#111111"
        ).pack(pady=(10, 2))

        self.campo_chave = tk.Entry(root, width=80)
        self.campo_chave.pack()

        self.preparar_pasta()
        self.adicionar_log("Simulação pronta.")
        self.adicionar_log("Os arquivos originais do projeto não serão alterados.")

    def preparar_pasta(self):
        self.pasta_teste.mkdir(parents=True, exist_ok=True)

    def adicionar_log(self, mensagem):
        self.log.insert(tk.END, mensagem + "\n")
        self.log.see(tk.END)

    def criar_teste(self):
        self.preparar_pasta()
        chave = Fernet.generate_key()
        arquivo_chave = self.pasta_teste / "chave.txt"
        arquivo_teste = self.pasta_teste / "documento_teste.txt"

        arquivo_chave.write_text(chave.decode("utf-8"), encoding="utf-8")
        arquivo_teste.write_text(
            "Documento de teste seguro.\nEste arquivo pode ser bloqueado e desbloqueado.",
            encoding="utf-8"
        )

        for arquivo in self.pasta_teste.glob("*.locked"):
            arquivo.unlink()

        self.campo_chave.delete(0, tk.END)
        self.campo_chave.insert(0, chave.decode("utf-8"))
        self.status.config(text="Estado: Arquivo criado", fg="white")
        self.adicionar_log("Nova chave criptográfica gerada.")
        self.adicionar_log(f"Chave salva em: {arquivo_chave}")
        self.adicionar_log(f"Arquivo de teste criado: {arquivo_teste}")
        messagebox.showinfo(
            "Teste criado",
            "A chave está no campo e também em chave.txt.\n"
            "Use o botão Bloquear para criptografar o documento de teste."
        )

    def bloquear(self):
        arquivo_teste = self.pasta_teste / "documento_teste.txt"
        arquivo_chave = self.pasta_teste / "chave.txt"

        if not arquivo_teste.exists():
            messagebox.showerror("Erro", "Crie primeiro o arquivo de teste.")
            return
        if not arquivo_chave.exists():
            messagebox.showerror("Erro", "Crie primeiro uma chave.")
            return

        chave = arquivo_chave.read_text(encoding="utf-8").strip().encode("utf-8")
        fernet = Fernet(chave)
        conteudo = arquivo_teste.read_bytes()
        arquivo_bloqueado = self.pasta_teste / "documento_teste.txt.locked"
        arquivo_bloqueado.write_bytes(fernet.encrypt(conteudo))
        arquivo_teste.unlink()

        self.status.config(text="Estado: Arquivo bloqueado", fg="red")
        self.adicionar_log("documento_teste.txt foi criptografado.")
        self.adicionar_log("Insira a chave do arquivo chave.txt para desbloquear.")
        messagebox.showwarning(
            "Arquivo bloqueado",
            "A demonstração bloqueou somente o documento de teste."
        )

    def desbloquear(self):
        arquivo_bloqueado = self.pasta_teste / "documento_teste.txt.locked"
        if not arquivo_bloqueado.exists():
            messagebox.showerror("Erro", "Não há arquivo bloqueado.")
            return

        chave = self.campo_chave.get().strip().encode("utf-8")
        if not chave:
            messagebox.showerror("Erro", "Insira a chave criptográfica.")
            return

        try:
            fernet = Fernet(chave)
            conteudo = fernet.decrypt(arquivo_bloqueado.read_bytes())
        except (InvalidToken, ValueError):
            messagebox.showerror("Erro", "Chave inválida.")
            return

        arquivo_teste = self.pasta_teste / "documento_teste.txt"
        arquivo_teste.write_bytes(conteudo)
        arquivo_bloqueado.unlink()

        self.status.config(text="Estado: Arquivo desbloqueado", fg="lime")
        self.adicionar_log("documento_teste.txt foi descriptografado.")
        messagebox.showinfo("Arquivo desbloqueado", "O documento de teste foi recuperado.")


if __name__ == "__main__":
    root = tk.Tk()
    app = SimulacaoRansomware(root)
    root.mainloop()
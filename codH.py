


import tkinter as tk
from tkinter import messagebox
import random
 
class SimulacaoRansomware:
    def __init__(self, root):
        self.root = root
        self.root.title("SIMULAÇÃO EDUCACIONAL - Ransomware Hospitalar")
        self.root.geometry("900x600")
        self.root.configure(bg="#111111")
 
        titulo = tk.Label(
            root,
            text="SIMULAÇÃO DE INCIDENTE DE RANSOMWARE",
            font=("Arial", 24, "bold"),
            fg="red",
            bg="#111111"
        )
        titulo.pack(pady=20)

        aviso = tk.Label(
            root,
            text="Pague o valor em bitcoins\nReceba os teus dados",
            font=("Arial", 16, "bold"),
            fg="#ff4444",
            bg="#111111",
            justify="center"
        )
        aviso.pack(pady=5)
 
        self.status = tk.Label(
            root,
            text="Estado do Hospital: Operacional",
            font=("Arial", 18),
            fg="white",
            bg="#111111"
        )
        self.status.pack(pady=10)
 
        self.log = tk.Text(root, height=18, width=90, bg="black", fg="lime")
        self.log.pack(pady=20)
 
        iniciar = tk.Button(
            root,
            text="Iniciar Simulação",
            command=self.iniciar_ataque,
            bg="red",
            fg="white",
            font=("Arial", 14)
        )
        iniciar.pack()
 
        self.etapa = 0
 
    def adicionar_log(self, mensagem):
        self.log.insert(tk.END, mensagem + "\n")
        self.log.see(tk.END)
 
    def iniciar_ataque(self):
        eventos = [
            "Acesso suspeito detectado na rede hospitalar...",
            "Conta de colaborador comprometida por phishing...",
            "Movimentação lateral dentro da rede...",
            "Servidores de registo clínico afectados...",
            "Base de dados de pacientes indisponível...",
            "Sistemas de marcação de consultas bloqueados...",
            "Servidores isolados pela equipa de resposta...",
            "Plano de recuperação de desastre activado..."
        ]
 
        if self.etapa < len(eventos):
            self.adicionar_log(eventos[self.etapa])
            self.etapa += 1
            self.root.after(1500, self.iniciar_ataque)
        else:
            self.finalizar_simulacao()
 
    def finalizar_simulacao(self):
        self.status.config(
            text="Estado do Hospital: Serviços Críticos Interrompidos",
            fg="red"
        )
 
        messagebox.showwarning(
            "Simulação",
            "Os sistemas foram afectados por ransomware.\n\n"
            "Esta é apenas uma simulação educativa."
        )
 
        self.adicionar_log("")
        self.adicionar_log("=== IMPACTOS ===")
        self.adicionar_log("• Registos clínicos indisponíveis")
        self.adicionar_log("• Consultas atrasadas")
        self.adicionar_log("• Necessidade de activar backups")
        self.adicionar_log("• Equipa de cibersegurança em resposta")
 
root = tk.Tk()
app = SimulacaoRansomware(root)
root.mainloop()
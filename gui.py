"""
MarketMinds GUI - Interface Gráfica para Análise de Ações
Interface moderna e intuitiva usando tkinter.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import os
from datetime import datetime
from main import run_analysis


class MarketMindsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("MarketMinds - Análise de Ações com IA")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Variáveis
        self.is_running = False
        self.current_result = None
        
        # Configurar estilo
        self.setup_styles()
        
        # Criar interface
        self.create_widgets()
        
        # Verificar API key na inicialização
        self.check_api_key()
    
    def setup_styles(self):
        """Configura estilos da interface."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Cores
        self.bg_color = "#f0f0f0"
        self.primary_color = "#2c3e50"
        self.accent_color = "#3498db"
        self.success_color = "#27ae60"
        self.error_color = "#e74c3c"
        
        self.root.configure(bg=self.bg_color)
    
    def create_widgets(self):
        """Cria todos os widgets da interface."""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_label = tk.Label(
            main_frame,
            text="🚀 MarketMinds",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.primary_color
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = tk.Label(
            main_frame,
            text="Sistema Multi-Agente de Análise de Ações com IA",
            font=("Arial", 11),
            bg=self.bg_color,
            fg="#7f8c8d"
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Frame de entrada
        input_frame = ttk.LabelFrame(main_frame, text="📊 Configuração da Análise", padding="15")
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Campo de entrada do ticker
        ttk.Label(input_frame, text="Ticker da Ação:", font=("Arial", 10, "bold")).grid(
            row=0, column=0, sticky=tk.W, pady=5
        )
        
        ticker_frame = ttk.Frame(input_frame)
        ticker_frame.grid(row=0, column=1, sticky=tk.EW, padx=(10, 0), pady=5)
        input_frame.columnconfigure(1, weight=1)
        
        self.ticker_entry = ttk.Entry(ticker_frame, font=("Arial", 11), width=30)
        self.ticker_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.ticker_entry.insert(0, "AAPL")
        self.ticker_entry.bind("<Return>", lambda e: self.start_analysis())
        
        # Botão de análise
        self.analyze_button = tk.Button(
            ticker_frame,
            text="🔍 Analisar",
            command=self.start_analysis,
            bg=self.accent_color,
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=5,
            cursor="hand2",
            relief=tk.FLAT,
            bd=0
        )
        self.analyze_button.pack(side=tk.LEFT, padx=(10, 0))
        
        # Exemplos de tickers
        examples_label = ttk.Label(
            input_frame,
            text="Exemplos: AAPL, TSLA, MSFT, PETR4.SA, VALE3.SA",
            font=("Arial", 9),
            foreground="#7f8c8d"
        )
        examples_label.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))
        
        # Frame de progresso
        progress_frame = ttk.LabelFrame(main_frame, text="📝 Progresso e Logs", padding="15")
        progress_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Área de texto com scroll
        self.log_text = scrolledtext.ScrolledText(
            progress_frame,
            wrap=tk.WORD,
            font=("Consolas", 10),
            bg="#ffffff",
            fg="#2c3e50",
            relief=tk.SUNKEN,
            borderwidth=2,
            padx=10,
            pady=10
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = ttk.Label(
            status_frame,
            text="⚪ Pronto para analisar",
            font=("Arial", 9),
            foreground="#7f8c8d"
        )
        self.status_label.pack(side=tk.LEFT)
        
        # Botões de ação
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill=tk.X)
        
        self.save_button = tk.Button(
            action_frame,
            text="💾 Salvar Relatório",
            command=self.save_report,
            bg=self.success_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            state=tk.DISABLED
        )
        self.save_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_button = tk.Button(
            action_frame,
            text="🗑️ Limpar",
            command=self.clear_logs,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 10),
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT
        )
        self.clear_button.pack(side=tk.LEFT)
        
        # Mensagem inicial
        self.log("Bem-vindo ao MarketMinds! 👋\n")
        self.log("Digite o ticker de uma ação e clique em 'Analisar' para começar.\n")
        self.log("=" * 60 + "\n\n")
    
    def log(self, message):
        """Adiciona mensagem na área de logs."""
        self.log_text.insert(tk.END, message)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def clear_logs(self):
        """Limpa a área de logs."""
        self.log_text.delete(1.0, tk.END)
        self.log("Logs limpos. Pronto para nova análise.\n\n")
    
    def check_api_key(self):
        """Verifica se a API key está configurada."""
        if not os.getenv("OPENAI_API_KEY"):
            self.log("⚠️  AVISO: OPENAI_API_KEY não encontrada no arquivo .env\n")
            self.log("Por favor, adicione sua chave OpenAI no arquivo .env\n\n")
            self.status_label.config(
                text="⚠️ API Key não configurada",
                foreground=self.error_color
            )
    
    def update_status(self, message, color="#7f8c8d"):
        """Atualiza a barra de status."""
        self.status_label.config(text=message, foreground=color)
    
    def start_analysis(self):
        """Inicia a análise em thread separada."""
        if self.is_running:
            messagebox.showwarning(
                "Análise em andamento",
                "Já existe uma análise em execução. Aguarde a conclusão."
            )
            return
        
        ticker = self.ticker_entry.get().strip().upper()
        
        if not ticker:
            messagebox.showerror("Erro", "Por favor, digite um ticker válido.")
            return
        
        # Preparar interface
        self.is_running = True
        self.analyze_button.config(state=tk.DISABLED, text="⏳ Analisando...")
        self.save_button.config(state=tk.DISABLED)
        self.update_status("🔄 Analisando...", self.accent_color)
        
        self.log("\n" + "=" * 60 + "\n")
        self.log(f"🚀 Iniciando análise para {ticker}\n")
        self.log("=" * 60 + "\n\n")
        
        # Executar em thread separada
        thread = threading.Thread(
            target=self.run_analysis_thread,
            args=(ticker,),
            daemon=True
        )
        thread.start()
    
    def run_analysis_thread(self, ticker):
        """Executa a análise em thread separada."""
        try:
            success, result, output_file, error = run_analysis(
                ticker,
                progress_callback=self.log
            )
            
            # Atualizar interface na thread principal
            self.root.after(0, self.analysis_complete, success, result, output_file, error)
            
        except Exception as e:
            self.root.after(0, self.analysis_complete, False, None, None, str(e))
    
    def analysis_complete(self, success, result, output_file, error):
        """Callback quando a análise é concluída."""
        self.is_running = False
        self.analyze_button.config(state=tk.NORMAL, text="🔍 Analisar")
        
        if success:
            self.current_result = result
            self.save_button.config(state=tk.NORMAL)
            self.update_status("✅ Análise concluída!", self.success_color)
            
            self.log("\n" + "=" * 60 + "\n")
            self.log("✅ ANÁLISE CONCLUÍDA COM SUCESSO!\n")
            self.log("=" * 60 + "\n\n")
            
            # Mostrar resultado no log
            if result:
                self.log("RELATÓRIO GERADO:\n")
                self.log("-" * 60 + "\n")
                self.log(result[:5000])  # Primeiros 5000 caracteres
                if len(result) > 5000:
                    self.log(f"\n\n[... {len(result) - 5000} caracteres restantes ...]\n")
                self.log("\n" + "-" * 60 + "\n\n")
            
            messagebox.showinfo(
                "Sucesso",
                f"Análise concluída com sucesso!\n\nRelatório salvo em:\n{output_file}"
            )
        else:
            self.update_status("❌ Erro na análise", self.error_color)
            self.log("\n" + "=" * 60 + "\n")
            self.log("❌ ERRO NA ANÁLISE\n")
            self.log("=" * 60 + "\n\n")
            
            if error:
                self.log(f"Erro: {error}\n\n")
            
            messagebox.showerror(
                "Erro",
                f"Erro durante a análise:\n\n{error}\n\nVerifique sua configuração."
            )
    
    def save_report(self):
        """Salva o relatório em um arquivo escolhido pelo usuário."""
        if not self.current_result:
            messagebox.showwarning("Aviso", "Nenhum relatório disponível para salvar.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".md",
            filetypes=[("Markdown", "*.md"), ("Text", "*.txt"), ("All Files", "*.*")],
            initialfile=f"relatorio_investimento_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        )
        
        if filename:
            try:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(self.current_result)
                messagebox.showinfo("Sucesso", f"Relatório salvo em:\n{filename}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar arquivo:\n{str(e)}")


def main():
    """Função principal da GUI."""
    root = tk.Tk()
    app = MarketMindsGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()


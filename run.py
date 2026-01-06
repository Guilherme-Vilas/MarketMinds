#!/usr/bin/env python3
"""
Script de inicialização do MarketMinds.
Tenta abrir a GUI, se não conseguir, usa a CLI.
"""

import sys
import os

# Garante que estamos usando Python 3
if sys.version_info < (3, 10):
    print("❌ Python 3.10 ou superior é necessário.")
    print(f"   Versão atual: {sys.version}")
    sys.exit(1)

def check_tkinter():
    """Verifica se tkinter está disponível."""
    try:
        import tkinter
        return True
    except ImportError:
        return False

def main():
    """Função principal que escolhe entre GUI e CLI."""
    
    # Verifica argumentos
    use_gui = "--gui" in sys.argv or "-g" in sys.argv
    use_cli = "--cli" in sys.argv or "-c" in sys.argv
    
    if use_cli:
        # Força uso da CLI
        from main import main as cli_main
        cli_main()
    elif use_gui or check_tkinter():
        # Tenta usar GUI
        try:
            from gui import main as gui_main
            gui_main()
        except ImportError as e:
            print("⚠️  Erro ao importar GUI:", str(e))
            print("🔄 Trocando para modo CLI...\n")
            from main import main as cli_main
            cli_main()
    else:
        # tkinter não disponível, usa CLI
        print("⚠️  tkinter não encontrado. Usando modo CLI.")
        print("💡 Para usar a GUI, instale: sudo apt-get install python3-tk\n")
        from main import main as cli_main
        cli_main()

if __name__ == "__main__":
    main()


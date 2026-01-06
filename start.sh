#!/bin/bash
# Script de inicialização do MarketMinds
# Detecta automaticamente o melhor modo (GUI ou CLI)

cd "$(dirname "$0")"

# Ativa o ambiente virtual se existir
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Verifica se python3 está disponível
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Python não encontrado. Por favor, instale Python 3.10 ou superior."
    exit 1
fi

# Executa o script principal
$PYTHON_CMD run.py "$@"


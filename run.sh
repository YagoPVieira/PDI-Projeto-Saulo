#!/bin/bash

# PDI Studio - Script de Execução
# Script simples para executar a aplicação

echo "🚀 Iniciando PDI Studio..."

# Verifica se o ambiente virtual existe
if [ ! -d ".venv" ]; then
    echo "❌ Ambiente virtual não encontrado."
    echo "   Execute ./install.sh primeiro para configurar o ambiente."
    exit 1
fi

# Ativa ambiente virtual
source .venv/bin/activate

# Verifica se as dependências estão instaladas
if ! python3 -c "import cv2, numpy, PIL, matplotlib" 2>/dev/null; then
    echo "❌ Dependências não encontradas."
    echo "   Execute ./install.sh primeiro para instalar as dependências."
    exit 1
fi

# Executa a aplicação
echo "✅ Executando PDI Studio..."
python3 main.py
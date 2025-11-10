#!/bin/bash

# PDI Studio - Script de Instalação
# Este script configura o ambiente e instala as dependências necessárias

echo "🖼️  PDI Studio - Sistema Interativo de Processamento de Imagens"
echo "================================================================"
echo ""

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

# Verifica versão do Python
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $PYTHON_VERSION encontrado"

# Cria ambiente virtual se não existir
if [ ! -d ".venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv .venv
    echo "✅ Ambiente virtual criado"
else
    echo "✅ Ambiente virtual já existe"
fi

# Ativa ambiente virtual
echo "🔄 Ativando ambiente virtual..."
source .venv/bin/activate

# Atualiza pip
echo "⬆️  Atualizando pip..."
pip install --upgrade pip

# Instala dependências
echo "📥 Instalando dependências..."
pip install -r requirements.txt

# Verifica se as instalações foram bem-sucedidas
echo ""
echo "🔍 Verificando instalações..."

python3 -c "
import sys
try:
    import cv2
    print('✅ OpenCV:', cv2.__version__)
except ImportError:
    print('❌ OpenCV não instalado')
    sys.exit(1)

try:
    import numpy as np
    print('✅ NumPy:', np.__version__)
except ImportError:
    print('❌ NumPy não instalado')
    sys.exit(1)

try:
    import PIL
    print('✅ Pillow:', PIL.__version__)
except ImportError:
    print('❌ Pillow não instalado')
    sys.exit(1)

try:
    import matplotlib
    print('✅ Matplotlib:', matplotlib.__version__)
except ImportError:
    print('❌ Matplotlib não instalado')
    sys.exit(1)

print('🎉 Todas as dependências instaladas com sucesso!')
"

# Cria imagens de exemplo
echo ""
echo "🖼️  Criando imagens de exemplo..."
python3 create_samples.py

# Executa testes
echo ""
echo "🧪 Executando testes..."
python3 test_pdi_studio.py

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Instalação concluída com sucesso!"
    echo ""
    echo "Para executar o PDI Studio:"
    echo "  source .venv/bin/activate"
    echo "  python3 main.py"
    echo ""
    echo "Ou use o script de execução:"
    echo "  ./run.sh"
    echo ""
    echo "📚 Consulte README.md para mais informações."
else
    echo ""
    echo "❌ Alguns testes falharam."
    echo "   Verifique as mensagens de erro acima."
    exit 1
fi
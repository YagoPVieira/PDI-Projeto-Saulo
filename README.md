# PDI Studio 🖼️
**Sistema Interativo de Processamento de Imagens**

PDI Studio é uma aplicação completa para processamento digital de imagens desenvolvida em Python com arquitetura MVC (Model-View-Controller). O sistema oferece uma interface gráfica moderna e intuitiva para realizar diversas operações de processamento de imagens.

## 🚀 Funcionalidades Principais

### 1. Gerenciamento de Imagens
- ✅ Abertura, salvamento e conversão entre formatos (.jpg, .png, .bmp, .tiff)
- ✅ Visualização lado a lado: imagem original e processada
- ✅ Reset da imagem para o estado inicial
- ✅ Propriedades detalhadas da imagem

### 2. Conversão de Sistemas de Cores
- ✅ Conversão entre RGB, RGBA, L (tons de cinza), HSV, CMYK e LAB
- ✅ Exibição dos valores dos canais de cor para o pixel selecionado
- ✅ Visualização comparativa antes/depois

### 3. Análise e Equalização de Histograma
- ✅ Exibição do histograma original e equalizado
- ✅ Ajuste manual de brilho e contraste por sliders
- ✅ Equalização automática (cv2.equalizeHist())
- ✅ CLAHE (Contrast Limited Adaptive Histogram Equalization)
- ✅ Estatísticas detalhadas (média, mediana, desvio padrão)

### 4. Limiarização (Thresholding)
- ✅ Limiarização global (valor fixo ou ajustável)
- ✅ Limiarização multissegmentada (2, 4, 8 ou 16 tons)
- ✅ Thresholding adaptativo (média e gaussiano)
- ✅ Método de Otsu automático
- ✅ Exibição da imagem binarizada e do histograma correspondente

### 5. Interface Gráfica Moderna
- ✅ Menus suspensos organizados (Arquivo, Editar, Imagem, Filtros, Análise, Ajuda)
- ✅ Área de visualização dupla (imagem original e processada)
- ✅ Painel lateral com controles organizados em abas
- ✅ Gráficos embutidos (Matplotlib) para exibir histogramas
- ✅ Histórico das operações realizadas
- ✅ Atalhos de teclado

## 🏗️ Arquitetura MVC

### Estrutura de Pastas
```
pdi_studio-main/
│
├── main.py                    # Ponto de entrada da aplicação
│
├── controllers/
│   └── controller.py          # Controlador principal que integra Model e View
│
├── models/
│   ├── model.py              # Gerenciamento principal de imagens
│   ├── color_model.py        # Conversões de sistemas de cores
│   ├── histogram_model.py    # Análise e equalização de histograma
│   ├── threshold_model.py    # Limiarização (global, Otsu, adaptativa)
│   └── utils.py              # Funções auxiliares (validação, logs, etc.)
│
├── views/
│   ├── view.py               # Janela principal e layout
│   ├── image_panel.py        # Área de exibição de imagens
│   ├── menu_bar.py           # Menus da aplicação
│   ├── control_panel.py      # Sliders, botões e histórico
│   └── histogram_canvas.py   # Exibição dos histogramas (Matplotlib + Tkinter)
│
├── assets/
│   ├── icons/                # Ícones da interface
│   └── samples/              # Imagens de teste
│
├── requirements.txt          # Dependências do projeto
└── README.md                # Documentação
```

## 🧠 Fluxo MVC (Resumo Operacional)

1. O usuário carrega uma imagem via **Menu → Arquivo → Abrir**
2. A **View** envia o evento ao **Controller**
3. O **Controller** chama o método `load_image(path)` do **Model**
4. O **Model** processa a imagem usando os modelos especializados
5. O **Controller** atualiza a **View** exibindo o resultado
6. O histórico de ações é atualizado automaticamente
7. Histogramas são calculados e exibidos em tempo real

## 🧰 Tecnologias Utilizadas

- **Tkinter** → Interface gráfica e menus
- **OpenCV (cv2)** → Processamento e manipulação de imagens
- **Pillow (PIL)** → Leitura, conversão e salvamento de imagens
- **Matplotlib** → Exibição de histogramas e gráficos
- **NumPy** → Manipulação matricial e operações matemáticas

## 📦 Instalação

1. **Clone o repositório:**
```bash
git clone <repository-url>
cd pdi_studio-main
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Execute a aplicação:**
```bash
python main.py
```

## 🎮 Como Usar

### Carregando uma Imagem
1. Vá em **Arquivo → Abrir** (ou Ctrl+O)
2. Selecione uma imagem nos formatos suportados
3. A imagem será exibida no painel esquerdo (Original)

### Aplicando Filtros
1. Use os menus **Filtros** ou **Imagem** para operações
2. Ou utilize o **Painel de Controle** à direita
3. A imagem processada aparecerá no painel direito

### Visualizando Histogramas
- Os histogramas são atualizados automaticamente
- Use **Análise → Histograma** para opções avançadas
- Compare histograma original vs. processado

### Ajustando Parâmetros
- Use as abas do **Painel de Controle**:
  - **Ajustes**: Brilho, contraste, equalização
  - **Threshold**: Limiarização com diferentes métodos
  - **Cores**: Conversões de espaço de cor
  - **Info**: Informações da imagem e pixels
  - **Histórico**: Log de todas as operações

## ⌨️ Atalhos de Teclado

| Atalho | Ação |
|--------|------|
| `Ctrl+O` | Abrir imagem |
| `Ctrl+S` | Salvar imagem |
| `Ctrl+Shift+S` | Salvar como... |
| `Ctrl+R` | Reset para original |
| `Ctrl+I` | Propriedades da imagem |
| `Ctrl+Q` | Sair |

## 🔧 Funcionalidades Avançadas

### Limiarização Inteligente
- **Otsu**: Threshold automático baseado no histograma
- **Adaptativo**: Threshold local baseado na vizinhança
- **Multissegmentação**: Divide a imagem em múltiplos níveis

### Análise Estatística
- Valores mínimo/máximo por canal
- Média e desvio padrão
- Informações detalhadas do pixel clicado

### Visualização Profissional
- Histogramas coloridos por canal
- Comparação lado a lado
- Interface escura moderna
- Gráficos exportáveis

## 🎨 Interface

A interface foi projetada com foco na usabilidade:

- **Painel Esquerdo**: Visualização lado a lado das imagens
- **Painel Direito**: Controles organizados em abas + histograma
- **Menu Superior**: Acesso completo a todas as funcionalidades
- **Tema Escuro**: Interface moderna e confortável

## 📚 Estrutura dos Modelos

### ColorModel
Responsável por todas as conversões entre espaços de cor:
- RGB ↔ BGR ↔ HSV ↔ LAB ↔ CMYK
- Informações detalhadas de pixels
- Suporte a imagens com diferentes números de canais

### HistogramModel
Gerencia análise e manipulação de histogramas:
- Cálculo de histogramas por canal
- Equalização global e CLAHE
- Ajustes de brilho e contraste
- Estatísticas detalhadas

### ThresholdModel
Implementa todos os métodos de limiarização:
- Thresholds globais (binário, truncado, etc.)
- Thresholds adaptativos
- Método de Otsu
- Multissegmentação configurável

## 🚧 Futuras Implementações

- [ ] Sistema de Undo/Redo
- [ ] Filtros morfológicos
- [ ] Detecção de bordas
- [ ] Operações geométricas (rotação, escala)
- [ ] Plugins personalizados
- [ ] Processamento em lote

## 🤝 Contribuição

Este projeto foi desenvolvido como sistema educacional para processamento digital de imagens. Contribuições são bem-vindas!

## 📄 Licença

Projeto desenvolvido para fins educacionais.

---

**PDI Studio** - *Transformando imagens em conhecimento* 🎓✨
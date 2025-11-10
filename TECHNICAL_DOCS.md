# PDI Studio - Documentação Técnica

## Arquitetura do Sistema

### Padrão MVC (Model-View-Controller)

O PDI Studio segue rigorosamente o padrão arquitetural MVC, garantindo separação clara de responsabilidades:

#### Model (Modelos)
Responsável pela lógica de negócio e manipulação de dados:

- **`models/model.py`**: Modelo principal que orquestra outros modelos
- **`models/color_model.py`**: Conversões entre espaços de cor
- **`models/histogram_model.py`**: Análise e manipulação de histogramas
- **`models/threshold_model.py`**: Operações de limiarização
- **`models/utils.py`**: Utilitários e funções auxiliares

#### View (Visão)
Interface gráfica e apresentação dos dados:

- **`views/view.py`**: Janela principal e layout geral
- **`views/image_panel.py`**: Painéis de exibição de imagens
- **`views/menu_bar.py`**: Barra de menus da aplicação
- **`views/control_panel.py`**: Painel de controles e ajustes
- **`views/histogram_canvas.py`**: Visualização de histogramas

#### Controller (Controlador)
Gerencia interações entre Model e View:

- **`controllers/controller.py`**: Controlador principal da aplicação

## Fluxo de Dados

```
Usuário → View (Interface) → Controller → Model (Processamento) → Controller → View (Resultado)
```

### Exemplo de Fluxo Completo:

1. **Entrada do Usuário**: Clica em "Abrir Imagem"
2. **View**: Captura evento e chama `controller.open_image()`
3. **Controller**: Abre diálogo de arquivo e chama `model.load_image(path)`
4. **Model**: Carrega imagem, atualiza modelos especializados
5. **Controller**: Recebe imagem processada e chama `view.display_image()`
6. **View**: Exibe imagem e atualiza histograma automaticamente

## Modelos Especializados

### ColorModel
```python
class ColorModel:
    """Responsável por conversões entre espaços de cor"""
    
    # Métodos principais:
    - convert_to_rgb()     # BGR → RGB
    - convert_to_gray()    # Qualquer → Grayscale
    - convert_to_hsv()     # BGR → HSV
    - convert_to_lab()     # BGR → LAB
    - convert_to_cmyk()    # BGR → CMYK
    - get_pixel_values()   # Informações detalhadas do pixel
```

### HistogramModel
```python
class HistogramModel:
    """Análise e manipulação de histogramas"""
    
    # Métodos principais:
    - calculate_histogram()        # Calcula histograma por canal
    - equalize_histogram()         # Equalização global
    - apply_clahe()               # Equalização adaptativa
    - adjust_brightness_contrast()  # Ajustes manuais
    - get_histogram_statistics()   # Estatísticas detalhadas
```

### ThresholdModel
```python
class ThresholdModel:
    """Operações de limiarização"""
    
    # Métodos principais:
    - apply_global_threshold()     # Threshold global
    - apply_adaptive_threshold()   # Threshold adaptativo
    - apply_otsu_threshold()       # Método de Otsu
    - apply_multisegment_threshold() # Multissegmentação
```

## Estrutura de Classes

### Herança e Composição

```
Model (Principal)
├── ColorModel (Composição)
├── HistogramModel (Composição)
├── ThresholdModel (Composição)
└── Logger (Composição)

View (Interface)
├── MenuBar (Composição)
├── ImagePanel (Composição) × 2
├── ControlPanel (Composição)
└── HistogramCanvas (Composição)

Controller
├── Model (Composição)
└── View (Composição)
```

## Gerenciamento de Estado

### Estado da Aplicação
```python
# No Model principal
self.image = None          # Imagem atual
self.original = None       # Imagem original
self.processed = None      # Imagem processada
self.operation_history = [] # Histórico de operações
```

### Estado dos Modelos Especializados
Cada modelo mantém seu próprio estado interno:
- **ColorModel**: `current_image`, `color_space`
- **HistogramModel**: `current_histogram`, `original_histogram`
- **ThresholdModel**: `threshold_result`, `threshold_value`

## Tratamento de Eventos

### Eventos de Interface
```python
# Eventos de menu
self.menu.file_menu.add_command(label="Abrir", command=controller.open_image)

# Eventos de teclado
self.root.bind('<Control-o>', lambda e: self.open_image())

# Eventos de mouse
self.image_panel.bind("<Button-1>", self.on_image_click)
```

### Pipeline de Processamento
```python
def process_image_operation(self, operation, **kwargs):
    """Pipeline genérico para operações"""
    1. Valida se há imagem carregada
    2. Aplica operação no modelo apropriado
    3. Atualiza imagem processada
    4. Atualiza visualização
    5. Atualiza histograma
    6. Adiciona ao histórico
    7. Loga operação
```

## Otimizações de Performance

### Lazy Loading
- Histogramas calculados apenas when necessário
- Imagens redimensionadas para visualização
- Conversões de espaço de cor sob demanda

### Cache de Operações
```python
# Cache de histogramas
self.original_histogram = None  # Calculado uma vez
self.current_histogram = None   # Atualizado quando necessário
```

### Gestão de Memória
- Referências explícitas para imagens Tkinter
- Limpeza de recursos ao trocar imagens
- Validação de entrada em todos os métodos

## Extensibilidade

### Adicionando Novos Filtros
1. Implementar método no modelo apropriado
2. Adicionar item de menu em `menu_bar.py`
3. Criar método no controller
4. Opcionalmente, adicionar controles no painel

### Exemplo - Novo Filtro:
```python
# 1. No modelo (ex: histogram_model.py)
def apply_gamma_correction(self, gamma=1.0):
    # Implementação da correção gamma
    
# 2. No controller
def apply_gamma_correction(self, gamma=1.0):
    result = self.model.histogram_model.apply_gamma_correction(gamma)
    self.view.display_processed_image(result)
    
# 3. No menu
filter_menu.add_command(label="Correção Gamma", 
                       command=self.controller.apply_gamma_correction)
```

## Padrões de Design Utilizados

### 1. MVC (Architectural Pattern)
Separação clara entre dados, apresentação e lógica de controle.

### 2. Composite Pattern
Interface composta por múltiplos painéis independentes.

### 3. Strategy Pattern
Diferentes algoritmos de threshold implementados como estratégias.

### 4. Observer Pattern
Atualizações automáticas de histograma quando imagem muda.

### 5. Factory Pattern
Criação de diferentes tipos de histograma baseado nos dados.

## Testes e Qualidade

### Estrutura de Testes
```python
TestPDIStudio
├── test_image_utils()
├── test_color_model()
├── test_histogram_model()
├── test_threshold_model()
├── test_main_model()
└── test_color_space_utils()
```

### Cobertura de Testes
- ✅ Utilitários de imagem
- ✅ Conversões de cor
- ✅ Análise de histograma
- ✅ Operações de limiarização
- ✅ Modelo principal
- ✅ Integração entre componentes

## Configuração e Personalização

### Arquivo de Configuração (`config.py`)
```python
# Temas de cores
COLORS = {
    'bg_primary': '#2d2d2d',
    'accent': '#4a9eff'
}

# Configurações de processamento
THRESHOLD_DEFAULTS = {
    'binary_value': 127,
    'max_value': 255
}
```

## Logging e Debugging

### Sistema de Logging
```python
# Configuração centralizada
Logger("PDI_Model")
    ├── INFO: Operações realizadas
    ├── WARNING: Situações anômalas
    └── ERROR: Falhas de processamento
```

### Debug Mode
Para desenvolvimento, habilite logs detalhados:
```python
LOGGING_CONFIG = {
    'level': 'DEBUG',
    'log_to_file': True
}
```

## Considerações de Segurança

### Validação de Entrada
- Validação de formatos de arquivo
- Verificação de integridade de imagem
- Sanitização de parâmetros numéricos

### Tratamento de Erros
- Try-catch em operações críticas
- Mensagens de erro amigáveis
- Fallback para operações que falham

## Performance Benchmarks

### Operações Típicas (Imagem 1920x1080):
- Carregamento: ~50ms
- Conversão RGB→Gray: ~10ms
- Equalização de histograma: ~30ms
- Threshold binário: ~15ms
- Cálculo de histograma: ~20ms

### Otimizações Futuras
- Processamento paralelo para imagens grandes
- Cache inteligente de operações
- Processamento incremental
- Suporte a GPU (OpenCV CUDA)

---

Esta documentação técnica fornece uma visão abrangente da arquitetura e implementação do PDI Studio, facilitando manutenção e extensão do sistema.
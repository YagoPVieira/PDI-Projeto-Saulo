"""
Configurações globais do PDI Studio
"""

# Configurações da Interface
WINDOW_TITLE = "PDI Studio - Sistema Interativo de Processamento de Imagens"
WINDOW_SIZE = "1600x900"
MIN_WINDOW_SIZE = (1200, 700)

# Cores da Interface (Tema Escuro)
COLORS = {
    'bg_primary': '#2d2d2d',      # Fundo principal
    'bg_secondary': '#333333',     # Fundo secundário
    'bg_panel': '#1e1e1e',        # Fundo dos painéis
    'bg_input': '#404040',        # Fundo de inputs
    'fg_primary': '#ffffff',      # Texto principal
    'fg_secondary': '#cccccc',    # Texto secundário
    'accent': '#4a9eff',         # Cor de destaque
    'success': '#4caf50',        # Verde para sucesso
    'warning': '#ff9800',        # Laranja para avisos
    'error': '#f44336'           # Vermelho para erros
}

# Configurações de Imagem
IMAGE_FORMATS = {
    'supported': ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'],
    'default_save': '.png',
    'max_display_size': (800, 600)
}

# Configurações de Histograma
HISTOGRAM_SETTINGS = {
    'bins': 256,
    'range': [0, 256],
    'colors': {
        'red': '#ff4444',
        'green': '#44ff44', 
        'blue': '#4444ff',
        'gray': '#ffffff'
    },
    'figure_size': (6, 4),
    'background_color': '#2d2d2d'
}

# Configurações de Threshold
THRESHOLD_DEFAULTS = {
    'binary_value': 127,
    'max_value': 255,
    'adaptive_block_size': 11,
    'adaptive_c': 2,
    'clahe_clip_limit': 2.0,
    'clahe_tile_size': (8, 8)
}

# Configurações de Logging
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'log_to_file': False,
    'log_file': 'pdi_studio.log'
}

# Atalhos de Teclado
KEYBOARD_SHORTCUTS = {
    '<Control-o>': 'open_image',
    '<Control-s>': 'save_image', 
    '<Control-S>': 'save_image_as',
    '<Control-r>': 'reset_image',
    '<Control-q>': 'quit_application',
    '<Control-i>': 'show_image_properties',
    '<Control-z>': 'undo_operation',
    '<Control-y>': 'redo_operation'
}

# Mensagens da Interface
MESSAGES = {
    'no_image_loaded': "Nenhuma imagem carregada.",
    'image_loaded': "Imagem carregada: {filename}",
    'image_saved': "Imagem salva: {filename}",
    'operation_applied': "Operação {operation} aplicada.",
    'error_loading': "Erro ao carregar imagem: {error}",
    'error_saving': "Erro ao salvar imagem: {error}",
    'reset_to_original': "Imagem resetada para estado original."
}

# Configurações dos Painéis
PANEL_CONFIG = {
    'control_panel_width': 350,
    'image_panel_padding': 5,
    'histogram_height': 300,
    'log_area_height': 200
}
import tkinter as tk

class MenuBar:
    """Barra de menu principal da aplicação"""
    
    def __init__(self, root, controller):
        self.controller = controller
        self.root = root
        self.menubar = tk.Menu(root)
        
        # Configura todos os menus
        self.setup_file_menu()
        self.setup_edit_menu()
        self.setup_image_menu()
        self.setup_filters_menu()
        self.setup_analysis_menu()
        self.setup_help_menu()
    
    def setup_file_menu(self):
        """Configura menu Arquivo"""
        file_menu = tk.Menu(self.menubar, tearoff=0)
        file_menu.add_command(label="Abrir...", accelerator="Ctrl+O", command=self.controller.open_image)
        file_menu.add_command(label="Salvar", accelerator="Ctrl+S", command=self.controller.save_image)
        file_menu.add_command(label="Salvar como...", accelerator="Ctrl+Shift+S", command=self.controller.save_image_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exportar histograma...", command=self.controller.export_histogram)
        file_menu.add_separator()
        file_menu.add_command(label="Propriedades da imagem", accelerator="Ctrl+I", command=self.controller.show_image_properties)
        file_menu.add_separator()
        file_menu.add_command(label="Sair", accelerator="Ctrl+Q", command=self.root.quit)
        self.menubar.add_cascade(label="Arquivo", menu=file_menu)
    
    def setup_edit_menu(self):
        """Configura menu Editar"""
        edit_menu = tk.Menu(self.menubar, tearoff=0)
        edit_menu.add_command(label="Desfazer", accelerator="Ctrl+Z", command=self.controller.undo_operation)
        edit_menu.add_command(label="Refazer", accelerator="Ctrl+Y", command=self.controller.redo_operation)
        edit_menu.add_separator()
        edit_menu.add_command(label="Reset para original", accelerator="Ctrl+R", command=self.controller.reset_image)
        edit_menu.add_separator()
        edit_menu.add_command(label="Copiar imagem", accelerator="Ctrl+C", command=self.controller.copy_image)
        edit_menu.add_command(label="Colar imagem", accelerator="Ctrl+V", command=self.controller.paste_image)
        self.menubar.add_cascade(label="Editar", menu=edit_menu)
    
    def setup_image_menu(self):
        """Configura menu Imagem"""
        image_menu = tk.Menu(self.menubar, tearoff=0)
        
        # Submenu de conversões de cor
        color_menu = tk.Menu(image_menu, tearoff=0)
        color_menu.add_command(label="RGB", command=lambda: self.controller.apply_color_conversion('RGB'))
        color_menu.add_command(label="RGBA", command=lambda: self.controller.apply_color_conversion('RGBA'))
        color_menu.add_command(label="Tons de Cinza (L)", command=lambda: self.controller.apply_color_conversion('GRAY'))
        color_menu.add_command(label="HSV", command=lambda: self.controller.apply_color_conversion('HSV'))
        color_menu.add_command(label="LAB", command=lambda: self.controller.apply_color_conversion('LAB'))
        color_menu.add_command(label="CMYK", command=lambda: self.controller.apply_color_conversion('CMYK'))
        image_menu.add_cascade(label="Conversões de Cor", menu=color_menu)
        
        image_menu.add_separator()
        
        # Ajustes de imagem
        image_menu.add_command(label="Ajustar Brilho/Contraste...", command=self.controller.show_brightness_contrast_dialog)
        image_menu.add_command(label="Níveis automáticos", command=self.controller.auto_levels)
        
        self.menubar.add_cascade(label="Imagem", menu=image_menu)
    
    def setup_filters_menu(self):
        """Configura menu Filtros"""
        filter_menu = tk.Menu(self.menubar, tearoff=0)
        
        # Equalização
        eq_menu = tk.Menu(filter_menu, tearoff=0)
        eq_menu.add_command(label="Equalização Global", command=self.controller.apply_equalization)
        eq_menu.add_command(label="CLAHE", command=self.controller.apply_clahe)
        eq_menu.add_command(label="Equalização por canal", command=self.controller.apply_channel_equalization)
        filter_menu.add_cascade(label="Equalização de Histograma", menu=eq_menu)
        
        filter_menu.add_separator()
        
        # Limiarização
        thresh_menu = tk.Menu(filter_menu, tearoff=0)
        
        # Threshold global
        global_thresh_menu = tk.Menu(thresh_menu, tearoff=0)
        global_thresh_menu.add_command(label="Binário", command=lambda: self.controller.apply_threshold_method('binary'))
        global_thresh_menu.add_command(label="Binário Invertido", command=lambda: self.controller.apply_threshold_method('binary_inv'))
        global_thresh_menu.add_command(label="Truncado", command=lambda: self.controller.apply_threshold_method('truncate'))
        global_thresh_menu.add_command(label="To-Zero", command=lambda: self.controller.apply_threshold_method('tozero'))
        global_thresh_menu.add_command(label="To-Zero Invertido", command=lambda: self.controller.apply_threshold_method('tozero_inv'))
        thresh_menu.add_cascade(label="Threshold Global", menu=global_thresh_menu)
        
        # Threshold adaptativo
        adaptive_thresh_menu = tk.Menu(thresh_menu, tearoff=0)
        adaptive_thresh_menu.add_command(label="Adaptativo (Média)", command=lambda: self.controller.apply_threshold_method('adaptive_mean'))
        adaptive_thresh_menu.add_command(label="Adaptativo (Gaussiano)", command=lambda: self.controller.apply_threshold_method('adaptive_gaussian'))
        thresh_menu.add_cascade(label="Threshold Adaptativo", menu=adaptive_thresh_menu)
        
        # Threshold automático
        thresh_menu.add_command(label="Otsu", command=lambda: self.controller.apply_threshold_method('otsu'))
        
        thresh_menu.add_separator()
        
        # Multissegmentação
        multi_thresh_menu = tk.Menu(thresh_menu, tearoff=0)
        multi_thresh_menu.add_command(label="2 tons", command=lambda: self.controller.apply_threshold_method('multisegment_2'))
        multi_thresh_menu.add_command(label="4 tons", command=lambda: self.controller.apply_threshold_method('multisegment_4'))
        multi_thresh_menu.add_command(label="8 tons", command=lambda: self.controller.apply_threshold_method('multisegment_8'))
        multi_thresh_menu.add_command(label="16 tons", command=lambda: self.controller.apply_threshold_method('multisegment_16'))
        thresh_menu.add_cascade(label="Multissegmentação", menu=multi_thresh_menu)
        
        filter_menu.add_cascade(label="Limiarização", menu=thresh_menu)
        
        self.menubar.add_cascade(label="Filtros", menu=filter_menu)
    
    def setup_analysis_menu(self):
        """Configura menu Análise"""
        analysis_menu = tk.Menu(self.menubar, tearoff=0)
        
        # Histograma
        hist_menu = tk.Menu(analysis_menu, tearoff=0)
        hist_menu.add_command(label="Mostrar Histograma", command=self.controller.show_histogram)
        hist_menu.add_command(label="Comparar Histogramas", command=self.controller.compare_histograms)
        hist_menu.add_command(label="Estatísticas", command=self.controller.show_histogram_statistics)
        hist_menu.add_separator()
        hist_menu.add_command(label="Salvar Histograma...", command=self.controller.save_histogram)
        analysis_menu.add_cascade(label="Histograma", menu=hist_menu)
        
        analysis_menu.add_separator()
        
        # Informações
        analysis_menu.add_command(label="Informações da Imagem", command=self.controller.show_image_info)
        analysis_menu.add_command(label="Informações do Pixel", command=self.controller.enable_pixel_info)
        
        analysis_menu.add_separator()
        
        # Medições
        measure_menu = tk.Menu(analysis_menu, tearoff=0)
        measure_menu.add_command(label="Valores Mínimo/Máximo", command=self.controller.show_min_max_values)
        measure_menu.add_command(label="Média e Desvio Padrão", command=self.controller.show_mean_std)
        analysis_menu.add_cascade(label="Medições", menu=measure_menu)
        
        self.menubar.add_cascade(label="Análise", menu=analysis_menu)
    
    def setup_help_menu(self):
        """Configura menu Ajuda"""
        help_menu = tk.Menu(self.menubar, tearoff=0)
        help_menu.add_command(label="Manual do Usuário", command=self.controller.show_user_manual)
        help_menu.add_command(label="Atalhos de Teclado", command=self.controller.show_keyboard_shortcuts)
        help_menu.add_separator()
        help_menu.add_command(label="Sobre o PDI Studio", command=self.controller.show_about)
        self.menubar.add_cascade(label="Ajuda", menu=help_menu)
    
    def update_menu_state(self, has_image=False):
        """Atualiza estado dos menus baseado na presença de imagem"""
        # Esta funcionalidade pode ser implementada para habilitar/desabilitar
        # itens de menu baseado no estado da aplicação
        pass

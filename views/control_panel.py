import tkinter as tk
from tkinter import ttk, scrolledtext

class ControlPanel:
    """Painel de controle com sliders, botões e histórico"""
    
    def __init__(self, root):
        self.frame = tk.Frame(root, bg="#333")
        self.controller = None  # Será definido externamente
        
        # Variáveis para controles (devem ser criadas primeiro)
        self.brightness_var = tk.DoubleVar(value=0)
        self.contrast_var = tk.DoubleVar(value=0)
        self.threshold_var = tk.DoubleVar(value=127)
        
        # Informações do pixel
        self.pixel_info_var = tk.StringVar(value="Clique na imagem para ver informações do pixel")
        
        # Notebook para organizar controles
        self.notebook = ttk.Notebook(self.frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Abas
        self.setup_adjustment_tab()
        self.setup_threshold_tab()
        self.setup_color_tab()
        self.setup_info_tab()
        self.setup_history_tab()
    
    def set_controller(self, controller):
        """Define o controlador"""
        self.controller = controller
    
    def setup_adjustment_tab(self):
        """Configura aba de ajustes de brilho/contraste"""
        adj_frame = ttk.Frame(self.notebook)
        self.notebook.add(adj_frame, text="Ajustes")
        
        # Brilho
        ttk.Label(adj_frame, text="Brilho:").pack(pady=(10, 0))
        self.brightness_scale = ttk.Scale(adj_frame, from_=-100, to=100, 
                                        variable=self.brightness_var,
                                        orient=tk.HORIZONTAL,
                                        command=self.on_brightness_change)
        self.brightness_scale.pack(fill=tk.X, padx=10, pady=5)
        
        self.brightness_label = ttk.Label(adj_frame, text="0")
        self.brightness_label.pack()
        
        # Contraste
        ttk.Label(adj_frame, text="Contraste:").pack(pady=(20, 0))
        self.contrast_scale = ttk.Scale(adj_frame, from_=-100, to=100,
                                      variable=self.contrast_var,
                                      orient=tk.HORIZONTAL,
                                      command=self.on_contrast_change)
        self.contrast_scale.pack(fill=tk.X, padx=10, pady=5)
        
        self.contrast_label = ttk.Label(adj_frame, text="0")
        self.contrast_label.pack()
        
        # Botões
        btn_frame = ttk.Frame(adj_frame)
        btn_frame.pack(fill=tk.X, padx=10, pady=20)
        
        ttk.Button(btn_frame, text="Aplicar", 
                  command=self.apply_brightness_contrast).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Reset", 
                  command=self.reset_adjustments).pack(side=tk.LEFT, padx=2)
        
        # Separador
        ttk.Separator(adj_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=20)
        
        # Equalização
        ttk.Label(adj_frame, text="Equalização:").pack()
        eq_frame = ttk.Frame(adj_frame)
        eq_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(eq_frame, text="Equalizar", 
                  command=self.apply_equalization).pack(side=tk.LEFT, padx=2)
        ttk.Button(eq_frame, text="CLAHE", 
                  command=self.apply_clahe).pack(side=tk.LEFT, padx=2)
    
    def setup_threshold_tab(self):
        """Configura aba de limiarização"""
        thresh_frame = ttk.Frame(self.notebook)
        self.notebook.add(thresh_frame, text="Threshold")
        
        # Valor do threshold
        ttk.Label(thresh_frame, text="Valor do Threshold:").pack(pady=(10, 0))
        self.threshold_scale = ttk.Scale(thresh_frame, from_=0, to=255,
                                       variable=self.threshold_var,
                                       orient=tk.HORIZONTAL,
                                       command=self.on_threshold_change)
        self.threshold_scale.pack(fill=tk.X, padx=10, pady=5)
        
        self.threshold_label = ttk.Label(thresh_frame, text="127")
        self.threshold_label.pack()
        
        # Métodos de threshold
        ttk.Label(thresh_frame, text="Métodos:").pack(pady=(20, 5))
        
        methods_frame = ttk.Frame(thresh_frame)
        methods_frame.pack(fill=tk.X, padx=10)
        
        # Primeira coluna
        col1 = ttk.Frame(methods_frame)
        col1.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        ttk.Button(col1, text="Binário", 
                  command=lambda: self.apply_threshold('binary')).pack(fill=tk.X, pady=1)
        ttk.Button(col1, text="Binário Inv.", 
                  command=lambda: self.apply_threshold('binary_inv')).pack(fill=tk.X, pady=1)
        ttk.Button(col1, text="Truncado", 
                  command=lambda: self.apply_threshold('truncate')).pack(fill=tk.X, pady=1)
        ttk.Button(col1, text="Otsu", 
                  command=lambda: self.apply_threshold('otsu')).pack(fill=tk.X, pady=1)
        
        # Segunda coluna  
        col2 = ttk.Frame(methods_frame)
        col2.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        ttk.Button(col2, text="Adaptativo", 
                  command=lambda: self.apply_threshold('adaptive_mean')).pack(fill=tk.X, pady=1)
        ttk.Button(col2, text="Multi-2", 
                  command=lambda: self.apply_threshold('multisegment_2')).pack(fill=tk.X, pady=1)
        ttk.Button(col2, text="Multi-4", 
                  command=lambda: self.apply_threshold('multisegment_4')).pack(fill=tk.X, pady=1)
        ttk.Button(col2, text="Multi-8", 
                  command=lambda: self.apply_threshold('multisegment_8')).pack(fill=tk.X, pady=1)
    
    def setup_color_tab(self):
        """Configura aba de conversões de cor"""
        color_frame = ttk.Frame(self.notebook)
        self.notebook.add(color_frame, text="Cores")
        
        ttk.Label(color_frame, text="Conversões de Cor:").pack(pady=(10, 5))
        
        conversions = [
            ("RGB", "RGB"),
            ("Tons de Cinza", "GRAY"),
            ("HSV", "HSV"),
            ("LAB", "LAB"),
            ("CMYK", "CMYK")
        ]
        
        for name, code in conversions:
            ttk.Button(color_frame, text=name,
                      command=lambda c=code: self.apply_color_conversion(c)).pack(
                      fill=tk.X, padx=10, pady=2)
    
    def setup_info_tab(self):
        """Configura aba de informações"""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="Info")
        
        # Informações do pixel
        ttk.Label(info_frame, text="Informações do Pixel:").pack(pady=(10, 5))
        self.pixel_info_label = ttk.Label(info_frame, textvariable=self.pixel_info_var,
                                        wraplength=300, justify=tk.LEFT)
        self.pixel_info_label.pack(fill=tk.X, padx=10, pady=5)
        
        # Separador
        ttk.Separator(info_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=20)
        
        # Informações da imagem
        ttk.Label(info_frame, text="Informações da Imagem:").pack(pady=(0, 5))
        self.image_info_frame = ttk.Frame(info_frame)
        self.image_info_frame.pack(fill=tk.X, padx=10)
        
        # Botões de ação
        ttk.Separator(info_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=20)
        
        action_frame = ttk.Frame(info_frame)
        action_frame.pack(fill=tk.X, padx=10)
        
        ttk.Button(action_frame, text="Reset Imagem", 
                  command=self.reset_image).pack(fill=tk.X, pady=2)
        ttk.Button(action_frame, text="Mostrar Estatísticas", 
                  command=self.show_statistics).pack(fill=tk.X, pady=2)
    
    def setup_history_tab(self):
        """Configura aba de histórico"""
        history_frame = ttk.Frame(self.notebook)
        self.notebook.add(history_frame, text="Histórico")
        
        ttk.Label(history_frame, text="Histórico de Ações:").pack(pady=(5, 0))
        
        # Área de log
        self.log_area = scrolledtext.ScrolledText(history_frame, width=40, height=20, 
                                                bg="#111", fg="white", font=("Consolas", 9))
        self.log_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Botão para limpar histórico
        ttk.Button(history_frame, text="Limpar Histórico", 
                  command=self.clear_history).pack(pady=5)
    
    # ========== Callbacks dos controles ==========
    def on_brightness_change(self, value):
        """Callback para mudança de brilho"""
        self.brightness_label.config(text=f"{int(float(value))}")
    
    def on_contrast_change(self, value):
        """Callback para mudança de contraste"""
        self.contrast_label.config(text=f"{int(float(value))}")
    
    def on_threshold_change(self, value):
        """Callback para mudança de threshold"""
        self.threshold_label.config(text=f"{int(float(value))}")
    
    # ========== Métodos de ação ==========
    def apply_brightness_contrast(self):
        """Aplica ajustes de brilho e contraste"""
        if self.controller:
            brightness = int(self.brightness_var.get())
            contrast = int(self.contrast_var.get())
            self.controller.apply_brightness_contrast(brightness, contrast)
    
    def reset_adjustments(self):
        """Reseta ajustes para valores padrão"""
        self.brightness_var.set(0)
        self.contrast_var.set(0)
        self.on_brightness_change(0)
        self.on_contrast_change(0)
    
    def apply_equalization(self):
        """Aplica equalização de histograma"""
        if self.controller:
            self.controller.apply_equalization()
    
    def apply_clahe(self):
        """Aplica CLAHE"""
        if self.controller:
            self.controller.apply_clahe()
    
    def apply_threshold(self, method):
        """Aplica limiarização"""
        if self.controller:
            threshold_value = int(self.threshold_var.get()) if method != 'otsu' else None
            self.controller.apply_threshold_method(method, threshold_value)
    
    def apply_color_conversion(self, color_space):
        """Aplica conversão de cor"""
        if self.controller:
            self.controller.apply_color_conversion(color_space)
    
    def reset_image(self):
        """Reseta imagem para estado original"""
        if self.controller:
            self.controller.reset_image()
    
    def show_statistics(self):
        """Mostra estatísticas da imagem"""
        if self.controller:
            self.controller.show_histogram_statistics()
    
    def clear_history(self):
        """Limpa o histórico"""
        self.log_area.delete(1.0, tk.END)
    
    # ========== Métodos públicos ==========
    def add_log(self, text):
        """Adiciona texto ao log"""
        self.log_area.insert(tk.END, f"> {text}\n")
        self.log_area.see(tk.END)
    
    def update_pixel_info(self, info_text):
        """Atualiza informações do pixel"""
        self.pixel_info_var.set(info_text)
    
    def update_image_info(self, info_dict):
        """Atualiza informações da imagem"""
        # Limpa frame atual
        for widget in self.image_info_frame.winfo_children():
            widget.destroy()
        
        if info_dict:
            for key, value in info_dict.items():
                if key in ['width', 'height', 'channels', 'format']:
                    label_text = f"{key.capitalize()}: {value}"
                    ttk.Label(self.image_info_frame, text=label_text).pack(anchor=tk.W)
    
    def get_brightness_contrast(self):
        """Retorna valores atuais de brilho e contraste"""
        return int(self.brightness_var.get()), int(self.contrast_var.get())
    
    def get_threshold_value(self):
        """Retorna valor atual do threshold"""
        return int(self.threshold_var.get())

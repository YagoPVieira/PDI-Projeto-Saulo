import tkinter as tk
from tkinter import ttk
from views.menu_bar import MenuBar
from views.image_panel import ImagePanel
from views.control_panel import ControlPanel
from views.histogram_canvas import HistogramCanvas

class View:
    """View principal da aplicação com layout MVC"""
    
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        
        # Configura o estilo
        self.setup_styles()
        
        # Menu superior
        self.menu = MenuBar(self.root, controller)
        self.root.config(menu=self.menu.menubar)
        
        # Frame principal
        self.main_frame = tk.Frame(self.root, bg="#2d2d2d")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame esquerdo para imagens
        self.image_frame = tk.Frame(self.main_frame, bg="#2d2d2d")
        self.image_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Frame direito para controles e histograma
        self.right_frame = tk.Frame(self.main_frame, bg="#333333", width=350)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
        self.right_frame.pack_propagate(False)
        
        # Painéis de imagem (original e processada)
        self.setup_image_panels()
        
        # Painel de controle
        self.control_panel = ControlPanel(self.right_frame)
        self.control_panel.frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, pady=(5, 0))
        
        # Canvas de histograma
        self.histogram_canvas = HistogramCanvas(self.right_frame, width=4, height=3)
        self.histogram_canvas.pack(side=tk.TOP, fill=tk.X, pady=(0, 5))
        
        # Imagens atuais
        self.original_image = None
        self.processed_image = None
    
    def setup_styles(self):
        """Configura estilos da interface"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configura cores escuras
        style.configure('TFrame', background='#2d2d2d')
        style.configure('TLabel', background='#2d2d2d', foreground='white')
        style.configure('TButton', background='#404040', foreground='white')
        style.map('TButton', background=[('active', '#505050')])
    
    def setup_image_panels(self):
        """Configura os painéis de visualização de imagens"""
        # Título para as imagens
        title_frame = tk.Frame(self.image_frame, bg="#2d2d2d")
        title_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(title_frame, text="Visualização de Imagens", 
                bg="#2d2d2d", fg="white", font=("Arial", 12, "bold")).pack()
        
        # Frame para as duas imagens lado a lado
        images_container = tk.Frame(self.image_frame, bg="#2d2d2d")
        images_container.pack(fill=tk.BOTH, expand=True)
        
        # Painel da imagem original
        original_frame = tk.Frame(images_container, bg="#1e1e1e", relief=tk.RAISED, bd=1)
        original_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 2.5))
        
        tk.Label(original_frame, text="Original", bg="#1e1e1e", fg="white", 
                font=("Arial", 10)).pack(pady=2)
        
        self.original_panel = ImagePanel(original_frame)
        self.original_panel.frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Painel da imagem processada
        processed_frame = tk.Frame(images_container, bg="#1e1e1e", relief=tk.RAISED, bd=1)
        processed_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(2.5, 0))
        
        tk.Label(processed_frame, text="Processada", bg="#1e1e1e", fg="white", 
                font=("Arial", 10)).pack(pady=2)
        
        self.processed_panel = ImagePanel(processed_frame)
        self.processed_panel.frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Bind para cliques nas imagens (para obter informações do pixel)
        self.original_panel.label.bind("<Button-1>", self.on_image_click)
        self.processed_panel.label.bind("<Button-1>", self.on_image_click)
    
    def display_original_image(self, image):
        """Exibe a imagem original"""
        self.original_image = image
        self.original_panel.show_image(image)
    
    def display_processed_image(self, image):
        """Exibe a imagem processada"""
        self.processed_image = image
        self.processed_panel.show_image(image)
    
    def display_image(self, image, is_original=True):
        """Exibe uma imagem (mantém compatibilidade com código existente)"""
        if is_original:
            self.display_original_image(image)
            # Se não há imagem processada, mostra a original nos dois painéis
            if self.processed_image is None:
                self.display_processed_image(image)
        else:
            self.display_processed_image(image)
    
    def clear_processed_image(self):
        """Limpa a imagem processada"""
        self.processed_image = None
        self.processed_panel.clear_image()
    
    def display_histogram(self, histogram_data, title="Histograma"):
        """Exibe o histograma"""
        self.histogram_canvas.plot_histogram(histogram_data, title)
    
    def display_histogram_comparison(self, original_hist, current_hist):
        """Exibe comparação de histogramas"""
        self.histogram_canvas.plot_comparison(original_hist, current_hist)
    
    def display_threshold_histogram(self, histogram_data, threshold_value=None):
        """Exibe histograma com linha de threshold"""
        self.histogram_canvas.plot_threshold_histogram(histogram_data, threshold_value)
    
    def display_statistics(self, stats_data):
        """Exibe estatísticas do histograma"""
        self.histogram_canvas.plot_statistics(stats_data)
    
    def on_image_click(self, event):
        """Manipula cliques nas imagens para mostrar informações do pixel"""
        # Calcula posição relativa na imagem
        widget = event.widget
        
        # Obtém dimensões do widget
        widget_width = widget.winfo_width()
        widget_height = widget.winfo_height()
        
        # Se há uma imagem, calcula a posição
        if hasattr(widget, 'image') and widget.image:
            # Coordenadas do clique no widget
            click_x = event.x
            click_y = event.y
            
            # Obtém a imagem atual do modelo para calcular proporções
            current_img = self.controller.model.get_current_image()
            if current_img is not None:
                img_height, img_width = current_img.shape[:2]
                
                # Calcula a escala da imagem no widget (assumindo centralização)
                scale_x = img_width / widget_width if widget_width > 0 else 1
                scale_y = img_height / widget_height if widget_height > 0 else 1
                
                # Converte coordenadas do widget para coordenadas da imagem
                img_x = int(click_x * scale_x)
                img_y = int(click_y * scale_y)
                
                # Garante que as coordenadas estão dentro dos limites
                img_x = max(0, min(img_x, img_width - 1))
                img_y = max(0, min(img_y, img_height - 1))
                
                # Obtém informações do pixel na imagem original
                pixel_info = self.controller.model.get_pixel_info(img_x, img_y)
                if pixel_info:
                    info_text = f"Pixel ({img_x}, {img_y}): "
                    for key, value in pixel_info.items():
                        if key not in ['x', 'y']:
                            info_text += f"{key.upper()}={value} "
                    self.log_action(info_text.strip())
                    self.update_pixel_info(pixel_info)
    
    def log_action(self, text):
        """Adiciona texto ao log de ações"""
        self.control_panel.add_log(text)
    
    def update_pixel_info(self, pixel_info):
        """Atualiza informações do pixel selecionado"""
        if pixel_info:
            info_text = "Pixel: "
            for key, value in pixel_info.items():
                if key not in ['x', 'y']:
                    info_text += f"{key.upper()}={value} "
            self.control_panel.update_pixel_info(info_text.strip())
    
    def show_image_info(self, info):
        """Mostra informações da imagem"""
        if info:
            info_text = f"Dimensões: {info['width']}x{info['height']}, "
            info_text += f"Canais: {info['channels']}, "
            info_text += f"Formato: {info.get('format', 'N/A')}"
            self.log_action(info_text)
    
    def get_histogram_canvas(self):
        """Retorna referência ao canvas de histograma"""
        return self.histogram_canvas
    
    def get_control_panel(self):
        """Retorna referência ao painel de controle"""
        return self.control_panel

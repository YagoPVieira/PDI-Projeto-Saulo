from tkinter import Tk, filedialog, messagebox, simpledialog
import os
import cv2
from models.model import Model
from views.view import View

class Controller:
    """Controlador principal da aplicação PDI Studio"""
    
    def __init__(self):
        self.root = Tk()
        self.root.title("PDI Studio - Sistema Interativo de Processamento de Imagens")
        self.root.geometry("1600x900")
        self.root.configure(bg="#2d2d2d")
        
        # Configurações da janela
        self.root.minsize(1200, 700)
        
        # Model
        self.model = Model()
        
        # View
        self.view = View(self.root, controller=self)
        
        # Conecta o controlador ao painel de controle
        self.view.control_panel.set_controller(self)
        
        # Binds de teclado
        self.setup_keyboard_shortcuts()
        
        # Estado da aplicação
        self.pixel_info_enabled = False
        
    def setup_keyboard_shortcuts(self):
        """Configura atalhos de teclado"""
        self.root.bind('<Control-o>', lambda e: self.open_image())
        self.root.bind('<Control-s>', lambda e: self.save_image())
        self.root.bind('<Control-S>', lambda e: self.save_image_as())
        self.root.bind('<Control-r>', lambda e: self.reset_image())
        self.root.bind('<Control-q>', lambda e: self.root.quit())
        self.root.bind('<Control-i>', lambda e: self.show_image_properties())
    
    # ========== Métodos principais ==========
    def run(self):
        """Inicia a aplicação"""
        self.root.mainloop()
    
    # ========== Gerenciamento de Arquivos ==========
    def open_image(self):
        """Abre uma imagem"""
        filetypes = [
            ("Todos os formatos suportados", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff;*.tif"),
            ("PNG", "*.png"),
            ("JPEG", "*.jpg;*.jpeg"),
            ("BMP", "*.bmp"),
            ("TIFF", "*.tiff;*.tif"),
            ("Todos os arquivos", "*.*")
        ]
        
        path = filedialog.askopenfilename(
            title="Selecione uma imagem",
            filetypes=filetypes
        )
        
        if path:
            image = self.model.load_image(path)
            if image:
                self.view.display_image(image, is_original=True)
                self.view.clear_processed_image()
                
                # Atualiza informações
                self.update_image_info()
                self.update_histogram()
                
                # Log
                filename = os.path.basename(path)
                self.view.log_action(f"Imagem carregada: {filename}")
            else:
                messagebox.showerror("Erro", "Não foi possível carregar a imagem.")
    
    def save_image(self):
        """Salva a imagem atual"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Se já há um caminho, salva diretamente
        if hasattr(self.model, 'image_path') and self.model.image_path:
            current_image = self.model.get_current_image()
            if self.model.save_image(self.model.image_path, current_image):
                self.view.log_action("Imagem salva.")
            else:
                messagebox.showerror("Erro", "Não foi possível salvar a imagem.")
        else:
            self.save_image_as()
    
    def save_image_as(self):
        """Salva a imagem com novo nome"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        filetypes = [
            ("PNG", "*.png"),
            ("JPEG", "*.jpg"),
            ("BMP", "*.bmp"),
            ("TIFF", "*.tiff")
        ]
        
        path = filedialog.asksaveasfilename(
            title="Salvar imagem como...",
            defaultextension=".png",
            filetypes=filetypes
        )
        
        if path:
            current_image = self.model.get_current_image()
            if self.model.save_image(path, current_image):
                filename = os.path.basename(path)
                self.view.log_action(f"Imagem salva como: {filename}")
            else:
                messagebox.showerror("Erro", "Não foi possível salvar a imagem.")
    
    def export_histogram(self):
        """Exporta o histograma atual"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        path = filedialog.asksaveasfilename(
            title="Exportar histograma",
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("PDF", "*.pdf"), ("SVG", "*.svg")]
        )
        
        if path:
            canvas = self.view.get_histogram_canvas()
            if canvas.save_plot(path):
                self.view.log_action(f"Histograma exportado: {os.path.basename(path)}")
            else:
                messagebox.showerror("Erro", "Não foi possível exportar o histograma.")
    
    # ========== Edição ==========
    def undo_operation(self):
        """Desfaz última operação"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Reset para imagem original como "undo"
        self.reset_image()
    
    def redo_operation(self):
        """Refaz operação"""
        messagebox.showinfo("Info", "Use o painel de controles para reaplicar operações.")
    
    def reset_image(self):
        """Reseta imagem para estado original"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        original = self.model.reset_image()
        if original:
            self.view.display_image(original, is_original=True)
            self.view.clear_processed_image()
            self.update_histogram()
            self.view.log_action("Imagem resetada para estado original.")
    
    def copy_image(self):
        """Copia caminho da imagem para clipboard"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        if hasattr(self.model, 'image_path') and self.model.image_path:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.model.image_path)
            self.view.log_action("Caminho da imagem copiado para clipboard.")
        else:
            messagebox.showinfo("Info", "Salve a imagem primeiro para copiar o caminho.")
    
    def paste_image(self):
        """Abre imagem do caminho no clipboard"""
        try:
            clipboard_text = self.root.clipboard_get()
            if os.path.exists(clipboard_text) and self.model.load_image(clipboard_text):
                image = self.model.to_tk_image(self.model.image)
                if image:
                    self.view.display_image(image, is_original=True)
                    self.view.clear_processed_image()
                    self.update_image_info()
                    self.update_histogram()
                    self.view.log_action(f"Imagem colada: {os.path.basename(clipboard_text)}")
            else:
                messagebox.showinfo("Info", "Clipboard não contém caminho de imagem válido.")
        except:
            messagebox.showinfo("Info", "Clipboard vazio ou conteúdo inválido.")
    
    # ========== Conversões de Cor ==========
    def apply_color_conversion(self, color_space):
        """Aplica conversão de espaço de cor"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        result = self.model.convert_color_space(color_space)
        if result:
            self.view.display_processed_image(result)
            self.update_histogram()
            self.view.log_action(f"Conversão para {color_space} aplicada.")
    
    # ========== Ajustes de Imagem ==========
    def apply_brightness_contrast(self, brightness=None, contrast=None):
        """Aplica ajustes de brilho e contraste"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Se não fornecidos, pega do painel de controle
        if brightness is None or contrast is None:
            brightness, contrast = self.view.control_panel.get_brightness_contrast()
            
        result = self.model.adjust_brightness_contrast(brightness, contrast)
        if result:
            self.view.display_processed_image(result)
            self.update_histogram()
            self.view.log_action(f"Brilho: {brightness}, Contraste: {contrast}")
    
    def show_brightness_contrast_dialog(self):
        """Mostra diálogo para ajuste de brilho/contraste"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Diálogo simples para brilho
        brightness = simpledialog.askinteger(
            "Ajuste de Brilho", 
            "Digite o valor do brilho (-100 a 100):",
            initialvalue=0,
            minvalue=-100,
            maxvalue=100
        )
        
        if brightness is not None:
            # Diálogo para contraste
            contrast = simpledialog.askinteger(
                "Ajuste de Contraste",
                "Digite o valor do contraste (-100 a 100):",
                initialvalue=0,
                minvalue=-100,
                maxvalue=100
            )
            
            if contrast is not None:
                self.apply_brightness_contrast(brightness, contrast)
    
    def auto_levels(self):
        """Ajuste automático de níveis"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Implementa ajuste automático básico
        result = self.model.apply_clahe(clip_limit=3.0)
        if result:
            self.view.display_processed_image(result)
            self.update_histogram()
            self.view.log_action("Ajuste automático de níveis aplicado.")
    
    # ========== Equalização ==========
    def apply_equalization(self):
        """Aplica equalização de histograma"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        result = self.model.equalize_histogram()
        if result:
            self.view.display_processed_image(result)
            self.update_histogram()
            self.view.log_action("Equalização de histograma aplicada.")
    
    def apply_clahe(self):
        """Aplica CLAHE"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        result = self.model.apply_clahe()
        if result:
            self.view.display_processed_image(result)
            self.update_histogram()
            self.view.log_action("CLAHE aplicado.")
    
    def apply_channel_equalization(self):
        """Equalização por canal separadamente"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        # Implementa equalização por canal usando o modelo de histograma
        current_img = self.model.get_current_image()
        if current_img is not None and len(current_img.shape) == 3:
            # Equaliza cada canal separadamente
            channels = cv2.split(current_img)
            eq_channels = []
            
            for channel in channels:
                eq_channel = cv2.equalizeHist(channel)
                eq_channels.append(eq_channel)
            
            # Reconstrói a imagem
            equalized = cv2.merge(eq_channels)
            self.model.processed = equalized
            
            result = self.model.to_tk_image(equalized)
            if result:
                self.view.display_processed_image(result)
                self.update_histogram()
                self.view.log_action("Equalização por canal aplicada.")
        else:
            messagebox.showinfo("Info", "Funcionalidade disponível apenas para imagens coloridas.")
    
    # ========== Limiarização ==========
    def apply_threshold_method(self, method, threshold_value=None):
        """Aplica método de limiarização"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        kwargs = {}
        
        # Métodos que não usam threshold_value
        no_threshold_methods = [
            'otsu', 'adaptive_mean', 'adaptive_gaussian',
            'multisegment_2', 'multisegment_4', 'multisegment_8', 'multisegment_16'
        ]
        
        # Adiciona threshold_value apenas para métodos que o suportam
        if method not in no_threshold_methods:
            if threshold_value is not None:
                kwargs['threshold_value'] = threshold_value
            else:
                # Pega valor do painel de controle
                kwargs['threshold_value'] = self.view.control_panel.get_threshold_value()
            
        result = self.model.apply_threshold(method, **kwargs)
        if result:
            self.view.display_processed_image(result)
            
            # Mostra histograma com linha de threshold
            hist_data = self.model.get_threshold_histogram()
            threshold_val = kwargs.get('threshold_value')
            self.view.display_threshold_histogram(hist_data, threshold_val)
            
            self.view.log_action(f"Limiarização {method} aplicada.")
    
    # ========== Análise ==========
    def show_histogram(self):
        """Mostra histograma da imagem atual"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        self.update_histogram()
    
    def compare_histograms(self):
        """Compara histograma original com atual"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        original_hist = self.model.get_original_histogram()
        current_hist = self.model.get_histogram()
        
        if original_hist and current_hist:
            self.view.display_histogram_comparison(original_hist, current_hist)
            self.view.log_action("Comparação de histogramas exibida.")
    
    def show_histogram_statistics(self):
        """Mostra estatísticas do histograma"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        stats = self.model.get_histogram_statistics()
        if stats:
            self.view.display_statistics(stats)
            self.view.log_action("Estatísticas do histograma exibidas.")
    
    def save_histogram(self):
        """Salva histograma"""
        self.export_histogram()
    
    def show_image_info(self):
        """Mostra informações da imagem"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        info = self.model.get_image_info()
        if info:
            self.view.show_image_info(info)
    
    def show_image_properties(self):
        """Mostra propriedades detalhadas da imagem"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        info = self.model.get_image_info()
        if info:
            props_text = f"""Propriedades da Imagem:
            
Dimensões: {info['width']} x {info['height']} pixels
Canais: {info['channels']}
Formato: {info.get('format', 'N/A')}
Tamanho: {info.get('size_bytes', 0)} bytes
Caminho: {info.get('path', 'N/A')}"""
            
            messagebox.showinfo("Propriedades da Imagem", props_text)
    
    def enable_pixel_info(self):
        """Habilita/desabilita informações do pixel"""
        self.pixel_info_enabled = not self.pixel_info_enabled
        status = "habilitado" if self.pixel_info_enabled else "desabilitado"
        self.view.log_action(f"Informações do pixel {status}.")
    
    def get_pixel_info(self, x, y):
        """Obtém informações do pixel (callback)"""
        if not self.pixel_info_enabled or not self.model.is_image_loaded():
            return None
            
        return self.model.get_pixel_info(x, y)
    
    def show_min_max_values(self):
        """Mostra valores mínimo e máximo"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        stats = self.model.get_histogram_statistics()
        if stats:
            min_max_text = ""
            for channel, data in stats.items():
                min_max_text += f"{channel.upper()}: Min={data['min']}, Max={data['max']}\n"
            messagebox.showinfo("Valores Mínimo/Máximo", min_max_text)
    
    def show_mean_std(self):
        """Mostra média e desvio padrão"""
        if not self.model.is_image_loaded():
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
            
        stats = self.model.get_histogram_statistics()
        if stats:
            mean_std_text = ""
            for channel, data in stats.items():
                mean_std_text += f"{channel.upper()}: Média={data['mean']:.2f}, DP={data['std']:.2f}\n"
            messagebox.showinfo("Média e Desvio Padrão", mean_std_text)
    
    # ========== Ajuda ==========
    def show_user_manual(self):
        """Mostra manual do usuário"""
        manual_text = """PDI Studio - Manual do Usuário

FUNCIONALIDADES PRINCIPAIS:

1. Gerenciamento de Imagens:
   - Abrir: Ctrl+O
   - Salvar: Ctrl+S
   - Reset: Ctrl+R

2. Conversões de Cor:
   - RGB, RGBA, Tons de Cinza, HSV, LAB, CMYK

3. Análise de Histograma:
   - Visualização e comparação
   - Equalização global e CLAHE
   - Estatísticas detalhadas

4. Limiarização:
   - Global (binário, truncado, etc.)
   - Adaptativo (média, gaussiano)
   - Automático (Otsu)
   - Multissegmentação (2, 4, 8, 16 tons)

5. Interface:
   - Visualização lado a lado
   - Painel de controle com sliders
   - Histogramas integrados
"""
        messagebox.showinfo("Manual do Usuário", manual_text)
    
    def show_keyboard_shortcuts(self):
        """Mostra atalhos de teclado"""
        shortcuts_text = """Atalhos de Teclado:

Ctrl+O - Abrir imagem
Ctrl+S - Salvar imagem
Ctrl+Shift+S - Salvar como...
Ctrl+R - Reset para original
Ctrl+I - Propriedades da imagem
Ctrl+Q - Sair

Ctrl+Z - Desfazer (não implementado)
Ctrl+Y - Refazer (não implementado)
Ctrl+C - Copiar (não implementado)
Ctrl+V - Colar (não implementado)
"""
        messagebox.showinfo("Atalhos de Teclado", shortcuts_text)
    
    def show_about(self):
        """Mostra informações sobre o programa"""
        about_text = """PDI Studio v1.0
Sistema Interativo de Processamento de Imagens

Desenvolvido em Python com:
- Tkinter (Interface gráfica)
- OpenCV (Processamento de imagens)
- Matplotlib (Visualização de histogramas)
- Pillow (Manipulação de imagens)
- NumPy (Operações matriciais)

Arquitetura: MVC (Model-View-Controller)

© 2024 - PDI Studio
"""
        messagebox.showinfo("Sobre o PDI Studio", about_text)
    
    # ========== Métodos auxiliares ==========
    def update_image_info(self):
        """Atualiza informações da imagem na interface"""
        if self.model.is_image_loaded():
            info = self.model.get_image_info()
            if info:
                self.view.control_panel.update_image_info(info)
    
    def update_histogram(self):
        """Atualiza visualização do histograma"""
        if self.model.is_image_loaded():
            hist_data = self.model.get_histogram()
            if hist_data:
                self.view.display_histogram(hist_data)
    
    # ========== Compatibilidade com código existente ==========
    def apply_gray(self):
        """Converte para tons de cinza (compatibilidade)"""
        self.apply_color_conversion('GRAY')

import cv2
from PIL import Image, ImageTk
import numpy as np
import os
from models.utils import ImageUtils, Logger, FileUtils
from models.color_model import ColorModel
from models.histogram_model import HistogramModel
from models.threshold_model import ThresholdModel

class Model:
    """Modelo principal que gerencia todas as operações de PDI"""
    
    def __init__(self):
        # Imagens
        self.image = None
        self.original = None
        self.processed = None
        
        # Histórico de operações
        self.operation_history = []
        
        # Modelos especializados
        self.color_model = ColorModel()
        self.histogram_model = HistogramModel()
        self.threshold_model = ThresholdModel()
        
        # Utilitários
        self.logger = Logger("PDI_Model")
        
        # Estado atual
        self.current_format = None
        self.image_path = None
        
    # ========== Gerenciamento de Imagens ==========
    def load_image(self, path):
        """Carrega uma imagem do disco"""
        try:
            if not FileUtils.is_image_file(path):
                self.logger.error(f"Formato de arquivo não suportado: {path}")
                return None
                
            # Carrega a imagem
            self.image = cv2.imread(path)
            if self.image is None:
                self.logger.error(f"Erro ao carregar imagem: {path}")
                return None
                
            # Salva cópia original
            self.original = self.image.copy()
            self.processed = None
            
            # Atualiza modelos
            self.color_model.set_image(self.image)
            self.histogram_model.set_image(self.image)
            self.threshold_model.set_image(self.image)
            
            # Salva informações
            self.image_path = path
            self.current_format = os.path.splitext(path)[1].lower()
            
            # Limpa histórico
            self.operation_history = []
            self.add_to_history("Imagem carregada", path)
            
            self.logger.info(f"Imagem carregada com sucesso: {path}")
            return self.to_tk_image(self.image)
            
        except Exception as e:
            self.logger.error(f"Erro ao carregar imagem {path}: {str(e)}")
            return None

    def save_image(self, path, image=None):
        """Salva a imagem atual ou especificada"""
        try:
            img_to_save = image if image is not None else self.get_current_image()
            if img_to_save is None:
                self.logger.error("Nenhuma imagem para salvar")
                return False
                
            success = cv2.imwrite(path, img_to_save)
            if success:
                self.add_to_history("Imagem salva", path)
                self.logger.info(f"Imagem salva com sucesso: {path}")
                return True
            else:
                self.logger.error(f"Erro ao salvar imagem: {path}")
                return False
                
        except Exception as e:
            self.logger.error(f"Erro ao salvar imagem {path}: {str(e)}")
            return False

    def reset_image(self):
        """Reseta a imagem para o estado original"""
        if self.original is not None:
            self.image = self.original.copy()
            self.processed = None
            
            # Atualiza modelos
            self.color_model.set_image(self.image)
            self.histogram_model.reset_to_original(self.original)
            self.threshold_model.set_image(self.image)
            
            self.add_to_history("Imagem resetada", "Estado original")
            self.logger.info("Imagem resetada para estado original")
            return self.to_tk_image(self.image)
        return None
    
    def get_current_image(self):
        """Retorna a imagem atual (processada ou original)"""
        return self.processed if self.processed is not None else self.image
    
    def get_original_image(self):
        """Retorna a imagem original"""
        return self.original
    
    # ========== Conversões de Cor ==========
    def convert_color_space(self, color_space):
        """Converte para um espaço de cor específico"""
        if self.image is None:
            return None
            
        try:
            converted = self.color_model.apply_conversion(color_space)
            if converted is not None:
                self.processed = converted
                self.add_to_history(f"Conversão para {color_space}", f"Espaço de cor: {color_space}")
                return self.to_tk_image(converted)
            return None
            
        except Exception as e:
            self.logger.error(f"Erro na conversão para {color_space}: {str(e)}")
            return None
    
    def get_pixel_info(self, x, y, color_space='BGR'):
        """Obtém informações do pixel nas coordenadas especificadas"""
        return self.color_model.get_pixel_values(x, y, color_space, self.get_current_image())
    
    # ========== Operações de Histograma ==========
    def get_histogram(self):
        """Obtém o histograma da imagem atual"""
        current_img = self.get_current_image()
        if current_img is not None:
            return self.histogram_model.calculate_histogram(current_img)
        return None
    
    def get_original_histogram(self):
        """Obtém o histograma da imagem original"""
        return self.histogram_model.get_original_histogram()
    
    def equalize_histogram(self):
        """Aplica equalização de histograma"""
        if self.image is None:
            return None
            
        try:
            equalized = self.histogram_model.equalize_histogram()
            if equalized is not None:
                self.processed = equalized
                self.add_to_history("Equalização de histograma", "cv2.equalizeHist()")
                return self.to_tk_image(equalized)
            return None
            
        except Exception as e:
            self.logger.error(f"Erro na equalização: {str(e)}")
            return None
    
    def adjust_brightness_contrast(self, brightness=0, contrast=0):
        """Ajusta brilho e contraste"""
        if self.image is None:
            return None
            
        try:
            adjusted = self.histogram_model.adjust_brightness_contrast(brightness, contrast)
            if adjusted is not None:
                self.processed = adjusted
                self.add_to_history(f"Ajuste B/C", f"Brilho: {brightness}, Contraste: {contrast}")
                return self.to_tk_image(adjusted)
            return None
            
        except Exception as e:
            self.logger.error(f"Erro no ajuste B/C: {str(e)}")
            return None
    
    def apply_clahe(self, clip_limit=2.0, tile_grid_size=(8, 8)):
        """Aplica CLAHE"""
        if self.image is None:
            return None
            
        try:
            clahe_result = self.histogram_model.apply_clahe(clip_limit, tile_grid_size)
            if clahe_result is not None:
                self.processed = clahe_result
                self.add_to_history("CLAHE", f"Clip: {clip_limit}, Grid: {tile_grid_size}")
                return self.to_tk_image(clahe_result)
            return None
            
        except Exception as e:
            self.logger.error(f"Erro no CLAHE: {str(e)}")
            return None
    
    def get_histogram_statistics(self):
        """Obtém estatísticas do histograma"""
        current_img = self.get_current_image()
        if current_img is not None:
            return self.histogram_model.get_histogram_statistics(current_img)
        return None
    
    # ========== Operações de Limiarização ==========
    def apply_threshold(self, method_name, **kwargs):
        """Aplica limiarização usando um método específico"""
        if self.image is None:
            return None
            
        try:
            result = self.threshold_model.apply_method(method_name, **kwargs)
            if result is not None:
                if isinstance(result, tuple):
                    thresholded, threshold_value = result
                    self.processed = thresholded
                    self.add_to_history(f"Threshold {method_name}", f"Valor: {threshold_value}")
                else:
                    thresholded = result
                    self.processed = thresholded
                    self.add_to_history(f"Threshold {method_name}", f"Método: {method_name}")
                
                return self.to_tk_image(thresholded)
            return None
            
        except Exception as e:
            self.logger.error(f"Erro na limiarização {method_name}: {str(e)}")
            return None
    
    def get_threshold_histogram(self):
        """Obtém histograma da imagem limiarizada"""
        return self.threshold_model.get_threshold_histogram()
    
    # ========== Operações Básicas (mantidas para compatibilidade) ==========
    def convert_to_gray(self):
        """Converte para tons de cinza"""
        return self.convert_color_space('GRAY')

    # ========== Utilitários ==========
    def to_tk_image(self, cv_image):
        """Converte imagem OpenCV para PhotoImage do Tkinter"""
        if cv_image is None:
            return None
            
        try:
            # Redimensiona para visualização se necessário
            display_img = ImageUtils.resize_for_display(cv_image)
            return ImageUtils.cv2_to_tk(display_img)
        except Exception as e:
            self.logger.error(f"Erro na conversão para Tkinter: {str(e)}")
            return None
    
    def add_to_history(self, operation, details=""):
        """Adiciona operação ao histórico"""
        self.operation_history.append({
            'operation': operation,
            'details': details,
            'timestamp': self.logger.logger.handlers[0].formatter.formatTime(
                self.logger.logger.makeRecord('', 0, '', 0, '', (), None)
            )
        })
    
    def get_operation_history(self):
        """Retorna o histórico de operações"""
        return self.operation_history
    
    def get_image_info(self):
        """Retorna informações sobre a imagem atual"""
        if self.image is None:
            return None
            
        height, width = self.image.shape[:2]
        channels = self.image.shape[2] if len(self.image.shape) == 3 else 1
        
        info = {
            'width': width,
            'height': height,
            'channels': channels,
            'format': self.current_format,
            'path': self.image_path,
            'size_bytes': self.image.nbytes if hasattr(self.image, 'nbytes') else 0
        }
        
        if self.image_path:
            file_info = FileUtils.get_file_info(self.image_path)
            if file_info:
                info.update(file_info)
                
        return info
    
    def is_image_loaded(self):
        """Verifica se há uma imagem carregada"""
        return self.image is not None

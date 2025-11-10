"""
Modelo para análise e equalização de histograma
"""
import cv2
import numpy as np
from models.utils import ImageUtils

class HistogramModel:
    """Classe responsável pela análise e manipulação de histogramas"""
    
    def __init__(self):
        self.current_image = None
        self.original_histogram = None
        self.current_histogram = None
    
    def set_image(self, image):
        """Define a imagem atual"""
        if ImageUtils.validate_image(image):
            self.current_image = image.copy()
            self.calculate_histogram()
            return True
        return False
    
    def calculate_histogram(self, image=None):
        """Calcula o histograma da imagem"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:  # Imagem colorida
            # Calcula histograma para cada canal
            hist_b = cv2.calcHist([img], [0], None, [256], [0, 256])
            hist_g = cv2.calcHist([img], [1], None, [256], [0, 256])
            hist_r = cv2.calcHist([img], [2], None, [256], [0, 256])
            
            histogram_data = {
                'blue': hist_b.flatten(),
                'green': hist_g.flatten(),
                'red': hist_r.flatten(),
                'type': 'color'
            }
        else:  # Imagem em tons de cinza
            hist = cv2.calcHist([img], [0], None, [256], [0, 256])
            histogram_data = {
                'gray': hist.flatten(),
                'type': 'grayscale'
            }
        
        self.current_histogram = histogram_data
        if self.original_histogram is None:
            self.original_histogram = histogram_data.copy()
            
        return histogram_data
    
    def equalize_histogram(self, image=None):
        """Aplica equalização de histograma"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:  # Imagem colorida
            # Converte para YUV para preservar informação de cor
            yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
            yuv[:, :, 0] = cv2.equalizeHist(yuv[:, :, 0])  # Equaliza apenas o canal Y
            equalized = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)
        else:  # Imagem em tons de cinza
            equalized = cv2.equalizeHist(img)
            
        # Atualiza a imagem atual
        if image is None:
            self.current_image = equalized
            self.calculate_histogram()
            
        return equalized
    
    def adjust_brightness(self, brightness_value, image=None):
        """Ajusta o brilho da imagem"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # brightness_value deve estar entre -100 e 100
        brightness_value = np.clip(brightness_value, -100, 100)
        
        # Converte para float para evitar overflow
        adjusted = img.astype(np.float32)
        adjusted = adjusted + brightness_value
        
        # Clamp os valores entre 0 e 255
        adjusted = np.clip(adjusted, 0, 255)
        adjusted = adjusted.astype(np.uint8)
        
        # Atualiza a imagem atual se não foi passada uma imagem específica
        if image is None:
            self.current_image = adjusted
            self.calculate_histogram()
            
        return adjusted
    
    def adjust_contrast(self, contrast_value, image=None):
        """Ajusta o contraste da imagem"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # contrast_value deve estar entre -100 e 100
        contrast_value = np.clip(contrast_value, -100, 100)
        
        # Converte para fator multiplicativo (0.0 a 3.0)
        factor = (contrast_value + 100) / 100.0
        
        # Converte para float para evitar overflow
        adjusted = img.astype(np.float32)
        adjusted = adjusted * factor
        
        # Clamp os valores entre 0 e 255
        adjusted = np.clip(adjusted, 0, 255)
        adjusted = adjusted.astype(np.uint8)
        
        # Atualiza a imagem atual se não foi passada uma imagem específica
        if image is None:
            self.current_image = adjusted
            self.calculate_histogram()
            
        return adjusted
    
    def adjust_brightness_contrast(self, brightness, contrast, image=None):
        """Ajusta brilho e contraste simultaneamente"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # Clamp os valores
        brightness = np.clip(brightness, -100, 100)
        contrast = np.clip(contrast, -100, 100)
        
        # Fator de contraste
        contrast_factor = (contrast + 100) / 100.0
        
        # Aplica as transformações
        adjusted = img.astype(np.float32)
        adjusted = adjusted * contrast_factor + brightness
        
        # Clamp os valores entre 0 e 255
        adjusted = np.clip(adjusted, 0, 255)
        adjusted = adjusted.astype(np.uint8)
        
        # Atualiza a imagem atual se não foi passada uma imagem específica
        if image is None:
            self.current_image = adjusted
            self.calculate_histogram()
            
        return adjusted
    
    def get_histogram_statistics(self, image=None):
        """Calcula estatísticas do histograma"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        stats = {}
        
        if len(img.shape) == 3:  # Imagem colorida
            for i, channel in enumerate(['blue', 'green', 'red']):
                channel_data = img[:, :, i].flatten()
                stats[channel] = {
                    'mean': float(np.mean(channel_data)),
                    'std': float(np.std(channel_data)),
                    'min': int(np.min(channel_data)),
                    'max': int(np.max(channel_data)),
                    'median': float(np.median(channel_data))
                }
        else:  # Imagem em tons de cinza
            channel_data = img.flatten()
            stats['gray'] = {
                'mean': float(np.mean(channel_data)),
                'std': float(np.std(channel_data)),
                'min': int(np.min(channel_data)),
                'max': int(np.max(channel_data)),
                'median': float(np.median(channel_data))
            }
        
        return stats
    
    def apply_clahe(self, clip_limit=2.0, tile_grid_size=(8, 8), image=None):
        """Aplica CLAHE (Contrast Limited Adaptive Histogram Equalization)"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size)
        
        if len(img.shape) == 3:  # Imagem colorida
            # Converte para LAB e aplica CLAHE apenas no canal L
            lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
            lab[:, :, 0] = clahe.apply(lab[:, :, 0])
            result = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        else:  # Imagem em tons de cinza
            result = clahe.apply(img)
            
        # Atualiza a imagem atual se não foi passada uma imagem específica
        if image is None:
            self.current_image = result
            self.calculate_histogram()
            
        return result
    
    def get_current_histogram(self):
        """Retorna o histograma atual"""
        return self.current_histogram
    
    def get_original_histogram(self):
        """Retorna o histograma original"""
        return self.original_histogram
    
    def reset_to_original(self, original_image):
        """Reseta para a imagem original"""
        if ImageUtils.validate_image(original_image):
            self.current_image = original_image.copy()
            self.calculate_histogram()
            self.original_histogram = self.current_histogram.copy()
            return True
        return False
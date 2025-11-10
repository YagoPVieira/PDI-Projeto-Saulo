"""
Modelo para limiarização (Thresholding)
"""
import cv2
import numpy as np
from models.utils import ImageUtils

class ThresholdModel:
    """Classe responsável pelas operações de limiarização"""
    
    def __init__(self):
        self.current_image = None
        self.threshold_result = None
        self.threshold_value = 127
        self.max_value = 255
    
    def set_image(self, image):
        """Define a imagem atual"""
        if ImageUtils.validate_image(image):
            self.current_image = image.copy()
            return True
        return False
    
    def apply_global_threshold(self, threshold_value=None, max_value=255, threshold_type=cv2.THRESH_BINARY, image=None):
        """Aplica limiarização global"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if threshold_value is not None:
            self.threshold_value = threshold_value
            
        # Converte para tons de cinza se necessário
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img.copy()
            
        # Aplica a limiarização
        ret, thresh = cv2.threshold(gray, self.threshold_value, max_value, threshold_type)
        
        # Converte de volta para BGR para visualização
        result = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
        
        # Salva o resultado
        if image is None:
            self.threshold_result = result
            
        return result, ret
    
    def apply_adaptive_threshold(self, max_value=255, adaptive_method=cv2.ADAPTIVE_THRESH_MEAN_C, 
                               threshold_type=cv2.THRESH_BINARY, block_size=11, c=2, image=None):
        """Aplica limiarização adaptativa"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # Converte para tons de cinza se necessário
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img.copy()
            
        # Garante que block_size é ímpar
        if block_size % 2 == 0:
            block_size += 1
            
        # Aplica limiarização adaptativa
        thresh = cv2.adaptiveThreshold(gray, max_value, adaptive_method, 
                                     threshold_type, block_size, c)
        
        # Converte de volta para BGR para visualização
        result = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
        
        # Salva o resultado
        if image is None:
            self.threshold_result = result
            
        return result
    
    def apply_otsu_threshold(self, image=None):
        """Aplica limiarização pelo método de Otsu"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # Converte para tons de cinza se necessário
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img.copy()
            
        # Aplica Otsu
        ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Converte de volta para BGR para visualização
        result = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
        
        # Salva o resultado e o valor encontrado
        if image is None:
            self.threshold_result = result
            self.threshold_value = ret
            
        return result, ret
    
    def apply_multisegment_threshold(self, num_levels=4, image=None):
        """Aplica limiarização multissegmentada"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        # Converte para tons de cinza se necessário
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img.copy()
            
        # Calcula os thresholds baseados no número de níveis
        levels = np.linspace(0, 255, num_levels + 1)[1:-1]  # Remove 0 e 255
        
        # Cria a imagem segmentada
        result = np.zeros_like(gray)
        
        for i, level in enumerate(levels):
            if i == 0:
                mask = gray <= level
            else:
                mask = (gray > levels[i-1]) & (gray <= level)
            
            # Atribui valor proporcional ao segmento
            result[mask] = int((255 / (len(levels) + 1)) * (i + 1))
        
        # Para pixels acima do último threshold
        result[gray > levels[-1]] = 255
        
        # Converte de volta para BGR para visualização
        result_bgr = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)
        
        # Salva o resultado
        if image is None:
            self.threshold_result = result_bgr
            
        return result_bgr, levels
    
    def apply_binary_threshold(self, threshold_value=None, image=None):
        """Aplica limiarização binária simples"""
        return self.apply_global_threshold(threshold_value, 255, cv2.THRESH_BINARY, image)
    
    def apply_binary_inv_threshold(self, threshold_value=None, image=None):
        """Aplica limiarização binária invertida"""
        return self.apply_global_threshold(threshold_value, 255, cv2.THRESH_BINARY_INV, image)
    
    def apply_truncate_threshold(self, threshold_value=None, image=None):
        """Aplica limiarização truncada"""
        return self.apply_global_threshold(threshold_value, 255, cv2.THRESH_TRUNC, image)
    
    def apply_tozero_threshold(self, threshold_value=None, image=None):
        """Aplica limiarização to-zero"""
        return self.apply_global_threshold(threshold_value, 255, cv2.THRESH_TOZERO, image)
    
    def apply_tozero_inv_threshold(self, threshold_value=None, image=None):
        """Aplica limiarização to-zero invertida"""
        return self.apply_global_threshold(threshold_value, 255, cv2.THRESH_TOZERO_INV, image)
    
    def get_threshold_histogram(self, image=None):
        """Calcula histograma da imagem limiarizada"""
        img = image if image is not None else self.threshold_result
        if not ImageUtils.validate_image(img):
            return None
            
        # Converte para tons de cinza se necessário
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img
            
        # Calcula o histograma
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        
        return {
            'gray': hist.flatten(),
            'type': 'threshold'
        }
    
    def get_available_methods(self):
        """Retorna lista de métodos de limiarização disponíveis"""
        return [
            ('binary', 'Binária', 'Pixels acima do threshold = 255, abaixo = 0'),
            ('binary_inv', 'Binária Invertida', 'Pixels acima do threshold = 0, abaixo = 255'),
            ('truncate', 'Truncada', 'Pixels acima do threshold = threshold, abaixo = valor original'),
            ('tozero', 'To-Zero', 'Pixels acima do threshold = valor original, abaixo = 0'),
            ('tozero_inv', 'To-Zero Invertida', 'Pixels acima do threshold = 0, abaixo = valor original'),
            ('adaptive_mean', 'Adaptativa (Média)', 'Threshold baseado na média local'),
            ('adaptive_gaussian', 'Adaptativa (Gaussiana)', 'Threshold baseado na média ponderada Gaussiana'),
            ('otsu', 'Otsu', 'Threshold automático pelo método de Otsu'),
            ('multisegment_2', 'Multissegmentada (2 tons)', 'Divide a imagem em 2 tons'),
            ('multisegment_4', 'Multissegmentada (4 tons)', 'Divide a imagem em 4 tons'),
            ('multisegment_8', 'Multissegmentada (8 tons)', 'Divide a imagem em 8 tons'),
            ('multisegment_16', 'Multissegmentada (16 tons)', 'Divide a imagem em 16 tons')
        ]
    
    def apply_method(self, method_name, **kwargs):
        """Aplica um método de limiarização específico"""
        method_map = {
            'binary': self.apply_binary_threshold,
            'binary_inv': self.apply_binary_inv_threshold,
            'truncate': self.apply_truncate_threshold,
            'tozero': self.apply_tozero_threshold,
            'tozero_inv': self.apply_tozero_inv_threshold,
            'otsu': self.apply_otsu_threshold,
            'adaptive_mean': lambda **kw: self.apply_adaptive_threshold(
                adaptive_method=cv2.ADAPTIVE_THRESH_MEAN_C, **kw
            ),
            'adaptive_gaussian': lambda **kw: self.apply_adaptive_threshold(
                adaptive_method=cv2.ADAPTIVE_THRESH_GAUSSIAN_C, **kw
            ),
            'multisegment_2': lambda **kw: self.apply_multisegment_threshold(num_levels=2, **kw),
            'multisegment_4': lambda **kw: self.apply_multisegment_threshold(num_levels=4, **kw),
            'multisegment_8': lambda **kw: self.apply_multisegment_threshold(num_levels=8, **kw),
            'multisegment_16': lambda **kw: self.apply_multisegment_threshold(num_levels=16, **kw)
        }
        
        if method_name in method_map:
            return method_map[method_name](**kwargs)
        else:
            raise ValueError(f"Método '{method_name}' não reconhecido")
    
    def get_current_threshold_value(self):
        """Retorna o valor atual do threshold"""
        return self.threshold_value
    
    def set_threshold_value(self, value):
        """Define o valor do threshold"""
        self.threshold_value = np.clip(value, 0, 255)
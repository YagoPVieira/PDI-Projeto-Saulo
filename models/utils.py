"""
Utilitários auxiliares para o PDI Studio
"""
import cv2
import numpy as np
from PIL import Image, ImageTk
import os
import logging
from datetime import datetime

class ImageUtils:
    """Classe com métodos utilitários para manipulação de imagens"""
    
    @staticmethod
    def validate_image(image):
        """Valida se a imagem é válida"""
        return image is not None and isinstance(image, np.ndarray)
    
    @staticmethod
    def resize_for_display(image, max_width=800, max_height=600):
        """Redimensiona a imagem para exibição mantendo proporção"""
        if not ImageUtils.validate_image(image):
            return None
            
        height, width = image.shape[:2]
        
        # Calcula o fator de escala
        scale_w = max_width / width
        scale_h = max_height / height
        scale = min(scale_w, scale_h, 1.0)  # Não aumenta a imagem
        
        if scale < 1.0:
            new_width = int(width * scale)
            new_height = int(height * scale)
            return cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)
        
        return image
    
    @staticmethod
    def cv2_to_pil(cv_image):
        """Converte imagem do OpenCV para PIL"""
        if not ImageUtils.validate_image(cv_image):
            return None
            
        if len(cv_image.shape) == 3:  # Colorida
            rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        else:  # Grayscale
            rgb_image = cv_image
            
        return Image.fromarray(rgb_image)
    
    @staticmethod
    def cv2_to_tk(cv_image):
        """Converte imagem do OpenCV para PhotoImage do Tkinter"""
        pil_image = ImageUtils.cv2_to_pil(cv_image)
        if pil_image:
            return ImageTk.PhotoImage(pil_image)
        return None
    
    @staticmethod
    def get_pixel_info(image, x, y):
        """Obtém informações do pixel nas coordenadas especificadas"""
        if not ImageUtils.validate_image(image):
            return None
            
        height, width = image.shape[:2]
        if 0 <= x < width and 0 <= y < height:
            if len(image.shape) == 3:  # Colorida
                b, g, r = image[y, x]
                return {'x': x, 'y': y, 'r': r, 'g': g, 'b': b}
            else:  # Grayscale
                value = image[y, x]
                return {'x': x, 'y': y, 'gray': value}
        return None

class Logger:
    """Classe para logging das operações"""
    
    def __init__(self, name="PDI_Studio", level=logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # Cria handler se não existir
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
    
    def info(self, message):
        self.logger.info(message)
    
    def error(self, message):
        self.logger.error(message)
    
    def warning(self, message):
        self.logger.warning(message)

class FileUtils:
    """Utilitários para operações com arquivos"""
    
    SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
    
    @staticmethod
    def is_image_file(filepath):
        """Verifica se o arquivo é uma imagem suportada"""
        if not os.path.exists(filepath):
            return False
        
        _, ext = os.path.splitext(filepath.lower())
        return ext in FileUtils.SUPPORTED_FORMATS
    
    @staticmethod
    def get_file_info(filepath):
        """Obtém informações do arquivo"""
        if not os.path.exists(filepath):
            return None
            
        stat = os.stat(filepath)
        return {
            'size': stat.st_size,
            'modified': datetime.fromtimestamp(stat.st_mtime),
            'name': os.path.basename(filepath),
            'extension': os.path.splitext(filepath)[1].lower()
        }

class ColorSpaceUtils:
    """Utilitários para conversão entre espaços de cor"""
    
    COLOR_SPACES = {
        'RGB': cv2.COLOR_BGR2RGB,
        'HSV': cv2.COLOR_BGR2HSV,
        'LAB': cv2.COLOR_BGR2LAB,
        'GRAY': cv2.COLOR_BGR2GRAY,
        'CMYK': None  # Será implementado separadamente
    }
    
    @staticmethod
    def bgr_to_cmyk(bgr_image):
        """Converte BGR para CMYK"""
        if not ImageUtils.validate_image(bgr_image):
            return None
            
        # Normaliza para 0-1
        bgr_norm = bgr_image.astype(np.float32) / 255.0
        
        # Converte BGR para RGB
        r, g, b = bgr_norm[:,:,2], bgr_norm[:,:,1], bgr_norm[:,:,0]
        
        # Calcula CMYK
        k = 1 - np.maximum(r, np.maximum(g, b))
        c = (1 - r - k) / (1 - k + 1e-8)
        m = (1 - g - k) / (1 - k + 1e-8)
        y = (1 - b - k) / (1 - k + 1e-8)
        
        # Converte de volta para 0-255
        cmyk = np.stack([c, m, y, k], axis=2) * 255
        return cmyk.astype(np.uint8)
    
    @staticmethod
    def get_channel_names(color_space):
        """Retorna os nomes dos canais para um espaço de cor"""
        names = {
            'RGB': ['Red', 'Green', 'Blue'],
            'BGR': ['Blue', 'Green', 'Red'],
            'HSV': ['Hue', 'Saturation', 'Value'],
            'LAB': ['L*', 'a*', 'b*'],
            'CMYK': ['Cyan', 'Magenta', 'Yellow', 'Black'],
            'GRAY': ['Gray']
        }
        return names.get(color_space, ['Canal 1', 'Canal 2', 'Canal 3'])
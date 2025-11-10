"""
Modelo para conversões de sistemas de cores
"""
import cv2
import numpy as np
from models.utils import ImageUtils, ColorSpaceUtils

class ColorModel:
    """Classe responsável pelas conversões entre sistemas de cores"""
    
    def __init__(self):
        self.current_image = None
        self.color_space = 'BGR'  # Padrão do OpenCV
    
    def set_image(self, image):
        """Define a imagem atual"""
        if ImageUtils.validate_image(image):
            self.current_image = image.copy()
            self.color_space = 'BGR'
            return True
        return False
    
    def convert_to_rgb(self, image=None):
        """Converte para RGB"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:
            converted = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        else:
            converted = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        
        return converted
    
    def convert_to_rgba(self, image=None):
        """Converte para RGBA"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:
            # BGR para RGBA
            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            rgba = cv2.cvtColor(rgb, cv2.COLOR_RGB2RGBA)
        else:
            # Grayscale para RGBA
            rgba = cv2.cvtColor(img, cv2.COLOR_GRAY2RGBA)
            
        return rgba
    
    def convert_to_gray(self, image=None):
        """Converte para tons de cinza (L)"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img.copy()
            
        return gray
    
    def convert_to_hsv(self, image=None):
        """Converte para HSV"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        else:
            # Converte grayscale para BGR primeiro
            bgr = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
            
        return hsv
    
    def convert_to_lab(self, image=None):
        """Converte para LAB"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 3:
            lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        else:
            # Converte grayscale para BGR primeiro
            bgr = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
            
        return lab
    
    def convert_to_cmyk(self, image=None):
        """Converte para CMYK"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        if len(img.shape) == 2:
            # Converte grayscale para BGR primeiro
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            
        return ColorSpaceUtils.bgr_to_cmyk(img)
    
    def get_pixel_values(self, x, y, color_space='BGR', image=None):
        """Obtém os valores dos canais de cor para um pixel específico"""
        img = image if image is not None else self.current_image
        if not ImageUtils.validate_image(img):
            return None
            
        height, width = img.shape[:2]
        if not (0 <= x < width and 0 <= y < height):
            return None
            
        # Converte para o espaço de cor desejado
        if color_space == 'RGB':
            converted = self.convert_to_rgb(img)
        elif color_space == 'RGBA':
            converted = self.convert_to_rgba(img)
        elif color_space == 'GRAY' or color_space == 'L':
            converted = self.convert_to_gray(img)
        elif color_space == 'HSV':
            converted = self.convert_to_hsv(img)
        elif color_space == 'LAB':
            converted = self.convert_to_lab(img)
        elif color_space == 'CMYK':
            converted = self.convert_to_cmyk(img)
        else:
            converted = img  # BGR por padrão
            
        if converted is None:
            return None
            
        # Obtém os valores do pixel
        if len(converted.shape) == 2:  # Grayscale
            value = int(converted[y, x])
            return {'gray': value}
        else:  # Multi-canal
            values = converted[y, x]
            channel_names = ColorSpaceUtils.get_channel_names(color_space)
            
            result = {}
            for i, name in enumerate(channel_names):
                if i < len(values):
                    result[name.lower()] = int(values[i])
                    
            return result
    
    def get_available_conversions(self):
        """Retorna lista de conversões disponíveis"""
        return [
            ('RGB', 'Vermelho, Verde, Azul'),
            ('RGBA', 'RGB + Canal Alpha'),
            ('GRAY', 'Tons de Cinza'),
            ('HSV', 'Matiz, Saturação, Valor'),
            ('LAB', 'Luminância, Verde-Vermelho, Azul-Amarelo'),
            ('CMYK', 'Ciano, Magenta, Amarelo, Preto')
        ]
    
    def apply_conversion(self, conversion_type):
        """Aplica uma conversão à imagem atual"""
        if not ImageUtils.validate_image(self.current_image):
            return None
            
        conversion_map = {
            'RGB': self.convert_to_rgb,
            'RGBA': self.convert_to_rgba,
            'GRAY': self.convert_to_gray,
            'HSV': self.convert_to_hsv,
            'LAB': self.convert_to_lab,
            'CMYK': self.convert_to_cmyk
        }
        
        if conversion_type in conversion_map:
            converted = conversion_map[conversion_type]()
            if converted is not None:
                # Para visualização, algumas conversões precisam ser adaptadas
                if conversion_type == 'CMYK':
                    # CMYK tem 4 canais, vamos mostrar apenas os 3 primeiros
                    display_img = converted[:, :, :3]
                elif conversion_type == 'RGBA':
                    # Remove o canal alpha para visualização
                    display_img = converted[:, :, :3]
                elif conversion_type == 'GRAY':
                    # Converte grayscale para BGR para visualização
                    display_img = cv2.cvtColor(converted, cv2.COLOR_GRAY2BGR)
                else:
                    # HSV e LAB podem ser visualizados diretamente
                    display_img = converted.copy()
                    
                return display_img
                
        return None
"""
Script de teste para verificar funcionalidades do PDI Studio
"""
import unittest
import sys
import os
import numpy as np
import cv2

# Adiciona o diretório do projeto ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.model import Model
from models.color_model import ColorModel
from models.histogram_model import HistogramModel
from models.threshold_model import ThresholdModel
from models.utils import ImageUtils, ColorSpaceUtils

class TestPDIStudio(unittest.TestCase):
    """Testes unitários para o PDI Studio"""
    
    def setUp(self):
        """Configura testes"""
        # Cria uma imagem de teste
        self.test_image = np.zeros((100, 100, 3), dtype=np.uint8)
        self.test_image[25:75, 25:75] = [255, 255, 255]  # Quadrado branco no centro
        
        # Cria uma imagem em tons de cinza
        self.test_gray = cv2.cvtColor(self.test_image, cv2.COLOR_BGR2GRAY)
        
        # Inicializa modelos
        self.model = Model()
        self.color_model = ColorModel()
        self.histogram_model = HistogramModel()
        self.threshold_model = ThresholdModel()
    
    def test_image_utils(self):
        """Testa utilitários de imagem"""
        print("Testando utilitários de imagem...")
        
        # Teste de validação
        self.assertTrue(ImageUtils.validate_image(self.test_image))
        self.assertFalse(ImageUtils.validate_image(None))
        
        # Teste de redimensionamento
        resized = ImageUtils.resize_for_display(self.test_image, 50, 50)
        self.assertIsNotNone(resized)
        self.assertLessEqual(resized.shape[0], 50)
        self.assertLessEqual(resized.shape[1], 50)
        
        # Teste de conversão para PIL
        pil_img = ImageUtils.cv2_to_pil(self.test_image)
        self.assertIsNotNone(pil_img)
        
        print("✓ Utilitários de imagem OK")
    
    def test_color_model(self):
        """Testa modelo de cores"""
        print("Testando modelo de cores...")
        
        # Define imagem
        self.color_model.set_image(self.test_image)
        
        # Teste de conversões
        rgb = self.color_model.convert_to_rgb()
        self.assertIsNotNone(rgb)
        
        gray = self.color_model.convert_to_gray()
        self.assertIsNotNone(gray)
        
        hsv = self.color_model.convert_to_hsv()
        self.assertIsNotNone(hsv)
        
        lab = self.color_model.convert_to_lab()
        self.assertIsNotNone(lab)
        
        cmyk = self.color_model.convert_to_cmyk()
        self.assertIsNotNone(cmyk)
        
        # Teste de informações do pixel
        pixel_info = self.color_model.get_pixel_values(50, 50, 'RGB')
        self.assertIsNotNone(pixel_info)
        
        print("✓ Modelo de cores OK")
    
    def test_histogram_model(self):
        """Testa modelo de histograma"""
        print("Testando modelo de histograma...")
        
        # Define imagem
        self.histogram_model.set_image(self.test_image)
        
        # Teste de cálculo de histograma
        hist = self.histogram_model.calculate_histogram()
        self.assertIsNotNone(hist)
        self.assertIn('type', hist)
        
        # Teste de equalização
        equalized = self.histogram_model.equalize_histogram()
        self.assertIsNotNone(equalized)
        
        # Teste de ajuste de brilho/contraste
        adjusted = self.histogram_model.adjust_brightness_contrast(10, 10)
        self.assertIsNotNone(adjusted)
        
        # Teste de CLAHE
        clahe_result = self.histogram_model.apply_clahe()
        self.assertIsNotNone(clahe_result)
        
        # Teste de estatísticas
        stats = self.histogram_model.get_histogram_statistics()
        self.assertIsNotNone(stats)
        
        print("✓ Modelo de histograma OK")
    
    def test_threshold_model(self):
        """Testa modelo de limiarização"""
        print("Testando modelo de limiarização...")
        
        # Define imagem
        self.threshold_model.set_image(self.test_image)
        
        # Teste de threshold binário
        binary_result, threshold_val = self.threshold_model.apply_binary_threshold(127)
        self.assertIsNotNone(binary_result)
        self.assertIsInstance(threshold_val, (int, float))
        
        # Teste de Otsu
        otsu_result, otsu_val = self.threshold_model.apply_otsu_threshold()
        self.assertIsNotNone(otsu_result)
        self.assertIsInstance(otsu_val, (int, float))
        
        # Teste de threshold adaptativo
        adaptive_result = self.threshold_model.apply_adaptive_threshold()
        self.assertIsNotNone(adaptive_result)
        
        # Teste de multissegmentação
        multi_result, levels = self.threshold_model.apply_multisegment_threshold(4)
        self.assertIsNotNone(multi_result)
        self.assertIsInstance(levels, np.ndarray)
        
        print("✓ Modelo de limiarização OK")
    
    def test_main_model(self):
        """Testa modelo principal"""
        print("Testando modelo principal...")
        
        # Simula carregamento de imagem
        success = self.model.color_model.set_image(self.test_image)
        self.assertTrue(success)
        
        # Simula algumas operações
        self.model.image = self.test_image.copy()
        self.model.original = self.test_image.copy()
        
        # Teste direto do modelo de cor (sem conversão Tkinter)
        converted_image = self.model.color_model.apply_conversion('GRAY')
        self.assertIsNotNone(converted_image)
        
        # Teste de equalização (sem conversão Tkinter)
        equalized_image = self.model.histogram_model.equalize_histogram(self.test_image)
        self.assertIsNotNone(equalized_image)
        
        # Teste de informações
        self.model.image_path = "test.jpg"
        self.model.current_format = ".jpg"
        info = self.model.get_image_info()
        self.assertIsNotNone(info)
        
        # Teste de histórico
        self.model.add_to_history("Teste", "Operação de teste")
        history = self.model.get_operation_history()
        self.assertGreater(len(history), 0)
        
        print("✓ Modelo principal OK")
    
    def test_color_space_utils(self):
        """Testa utilitários de espaço de cor"""
        print("Testando utilitários de espaço de cor...")
        
        # Teste de conversão CMYK
        cmyk = ColorSpaceUtils.bgr_to_cmyk(self.test_image)
        self.assertIsNotNone(cmyk)
        self.assertEqual(cmyk.shape[2], 4)  # 4 canais
        
        # Teste de nomes de canais
        rgb_names = ColorSpaceUtils.get_channel_names('RGB')
        self.assertEqual(len(rgb_names), 3)
        self.assertIn('Red', rgb_names)
        
        cmyk_names = ColorSpaceUtils.get_channel_names('CMYK')
        self.assertEqual(len(cmyk_names), 4)
        self.assertIn('Cyan', cmyk_names)
        
        print("✓ Utilitários de espaço de cor OK")

def run_tests():
    """Executa todos os testes"""
    print("=" * 50)
    print("EXECUTANDO TESTES DO PDI STUDIO")
    print("=" * 50)
    
    # Cria suite de testes
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPDIStudio)
    
    # Executa testes
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "=" * 50)
    if result.wasSuccessful():
        print("✅ TODOS OS TESTES PASSARAM!")
    else:
        print("❌ ALGUNS TESTES FALHARAM:")
        for failure in result.failures:
            print(f"  - {failure[0]}: {failure[1]}")
        for error in result.errors:
            print(f"  - {error[0]}: {error[1]}")
    print("=" * 50)
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
"""
Script para gerar imagens de exemplo para o PDI Studio
"""
import cv2
import numpy as np
import os

def create_sample_images():
    """Cria imagens de exemplo para testes"""
    
    # Diretório de saída
    output_dir = "assets/samples"
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Imagem em tons de cinza gradiente
    gray_img = np.zeros((300, 400), dtype=np.uint8)
    for i in range(400):
        gray_img[:, i] = int((i / 400) * 255)
    cv2.imwrite(os.path.join(output_dir, "gradient_gray.bmp"), gray_img)
    
    # 2. Imagem colorida com padrão
    color_img = np.zeros((300, 400, 3), dtype=np.uint8)
    
    # Quadrante azul
    color_img[0:150, 0:200] = [255, 0, 0]  # BGR - Azul
    # Quadrante verde
    color_img[0:150, 200:400] = [0, 255, 0]  # Verde
    # Quadrante vermelho
    color_img[150:300, 0:200] = [0, 0, 255]  # Vermelho
    # Quadrante branco
    color_img[150:300, 200:400] = [255, 255, 255]  # Branco
    
    cv2.imwrite(os.path.join(output_dir, "color_pattern.bmp"), color_img)
    
    # 3. Imagem com ruído para testes de threshold
    noisy_img = np.random.randint(0, 256, (300, 400), dtype=np.uint8)
    cv2.imwrite(os.path.join(output_dir, "noisy.bmp"), noisy_img)
    
    # 4. Imagem com círculos para teste
    circles_img = np.zeros((300, 400), dtype=np.uint8)
    cv2.circle(circles_img, (100, 100), 50, 255, -1)
    cv2.circle(circles_img, (300, 100), 40, 128, -1)
    cv2.circle(circles_img, (100, 200), 60, 200, -1)
    cv2.circle(circles_img, (300, 200), 30, 80, -1)
    cv2.imwrite(os.path.join(output_dir, "circles.bmp"), circles_img)
    
    print("Imagens de exemplo criadas em assets/samples/")

if __name__ == "__main__":
    create_sample_images()
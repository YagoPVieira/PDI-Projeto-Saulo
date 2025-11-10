import tkinter as tk
from tkinter import Label

class ImagePanel:
    """Painel para exibição de imagens"""
    
    def __init__(self, root):
        self.frame = tk.Frame(root, bg="#222")
        self.label = Label(self.frame, bg="#222", fg="white", 
                          text="Nenhuma imagem carregada",
                          font=("Arial", 10))
        # Preenche o espaço disponível do painel
        self.label.pack(fill="both", expand=True)
        
        # Referência da imagem atual
        self.current_image = None

    def show_image(self, image):
        """Exibe uma imagem no painel"""
        if image is not None:
            self.label.config(image=image, text="")
            self.label.image = image  # mantém referência
            self.current_image = image
        else:
            self.clear_image()
    
    def clear_image(self):
        """Limpa a imagem do painel"""
        self.label.config(image="", text="Nenhuma imagem")
        self.label.image = None
        self.current_image = None
    
    def get_current_image(self):
        """Retorna a imagem atual"""
        return self.current_image
    
    def set_placeholder_text(self, text):
        """Define texto placeholder quando não há imagem"""
        if self.current_image is None:
            self.label.config(text=text)

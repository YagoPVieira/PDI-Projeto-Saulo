"""
Canvas para exibição de histogramas usando Matplotlib
"""
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

class HistogramCanvas:
    """Canvas para exibir histogramas integrado ao Tkinter"""
    
    def __init__(self, parent, width=6, height=4):
        self.parent = parent
        self.frame = ttk.Frame(parent)
        
        # Configura o matplotlib para usar estilo escuro
        plt.style.use('dark_background')
        
        # Cria a figura
        self.figure = Figure(figsize=(width, height), facecolor='#2d2d2d')
        self.canvas = FigureCanvasTkAgg(self.figure, self.frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Variáveis de controle
        self.current_histogram = None
        self.show_original = True
        self.show_current = True
        
        # Toolbar para navegação (opcional)
        # toolbar = NavigationToolbar2Tk(self.canvas, self.frame)
        # toolbar.update()
        
    def plot_histogram(self, histogram_data, title="Histograma"):
        """Plota um histograma"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor('#1e1e1e')
        
        if histogram_data is None:
            ax.text(0.5, 0.5, 'Nenhum histograma disponível', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, color='white')
            self.canvas.draw()
            return
            
        # Define cores para cada canal
        colors = {'red': '#ff4444', 'green': '#44ff44', 'blue': '#4444ff', 'gray': '#ffffff'}
        
        if histogram_data['type'] == 'color':
            # Histograma colorido
            channels = ['blue', 'green', 'red']
            for channel in channels:
                if channel in histogram_data:
                    ax.plot(range(256), histogram_data[channel], 
                           color=colors[channel], alpha=0.7, linewidth=1.5, label=channel.capitalize())
            ax.legend()
        else:
            # Histograma em tons de cinza
            if 'gray' in histogram_data:
                ax.plot(range(256), histogram_data['gray'], 
                       color=colors['gray'], linewidth=1.5)
        
        ax.set_xlim([0, 255])
        ax.set_xlabel('Intensidade', color='white')
        ax.set_ylabel('Frequência', color='white')
        ax.set_title(title, color='white')
        ax.grid(True, alpha=0.3)
        ax.tick_params(colors='white')
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def plot_comparison(self, original_hist, current_hist, titles=None):
        """Plota comparação entre histograma original e atual"""
        if titles is None:
            titles = ["Histograma Original", "Histograma Atual"]
            
        self.figure.clear()
        
        # Subplot para histograma original
        ax1 = self.figure.add_subplot(211)
        ax1.set_facecolor('#1e1e1e')
        self._plot_single_histogram(ax1, original_hist, titles[0])
        
        # Subplot para histograma atual  
        ax2 = self.figure.add_subplot(212)
        ax2.set_facecolor('#1e1e1e')
        self._plot_single_histogram(ax2, current_hist, titles[1])
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def _plot_single_histogram(self, ax, histogram_data, title):
        """Plota um único histograma em um subplot"""
        if histogram_data is None:
            ax.text(0.5, 0.5, 'Nenhum histograma disponível', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, color='white')
            return
            
        colors = {'red': '#ff4444', 'green': '#44ff44', 'blue': '#4444ff', 'gray': '#ffffff'}
        
        if histogram_data['type'] == 'color':
            channels = ['blue', 'green', 'red']
            for channel in channels:
                if channel in histogram_data:
                    ax.plot(range(256), histogram_data[channel], 
                           color=colors[channel], alpha=0.7, linewidth=1, label=channel.capitalize())
            ax.legend(fontsize=8)
        else:
            if 'gray' in histogram_data:
                ax.plot(range(256), histogram_data['gray'], 
                       color=colors['gray'], linewidth=1)
        
        ax.set_xlim([0, 255])
        ax.set_xlabel('Intensidade', color='white', fontsize=8)
        ax.set_ylabel('Frequência', color='white', fontsize=8)
        ax.set_title(title, color='white', fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.tick_params(colors='white', labelsize=7)
    
    def plot_threshold_histogram(self, histogram_data, threshold_value=None):
        """Plota histograma com linha de threshold"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor('#1e1e1e')
        
        if histogram_data is None:
            ax.text(0.5, 0.5, 'Nenhum histograma disponível', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, color='white')
            self.canvas.draw()
            return
            
        # Plota o histograma
        if 'gray' in histogram_data:
            ax.plot(range(256), histogram_data['gray'], 
                   color='white', linewidth=1.5)
            
            # Adiciona linha do threshold se fornecido
            if threshold_value is not None:
                ax.axvline(x=threshold_value, color='red', linestyle='--', 
                          linewidth=2, label=f'Threshold: {threshold_value}')
                ax.legend()
        
        ax.set_xlim([0, 255])
        ax.set_xlabel('Intensidade', color='white')
        ax.set_ylabel('Frequência', color='white')
        ax.set_title('Histograma com Threshold', color='white')
        ax.grid(True, alpha=0.3)
        ax.tick_params(colors='white')
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def plot_statistics(self, stats_data):
        """Plota estatísticas do histograma"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor('#1e1e1e')
        
        if stats_data is None:
            ax.text(0.5, 0.5, 'Nenhuma estatística disponível', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, color='white')
            self.canvas.draw()
            return
        
        # Prepara dados para o gráfico de barras
        channels = list(stats_data.keys())
        metrics = ['mean', 'median', 'std']
        
        x = np.arange(len(channels))
        width = 0.25
        
        colors = ['#ff4444', '#44ff44', '#4444ff']
        
        for i, metric in enumerate(metrics):
            values = [stats_data[ch].get(metric, 0) for ch in channels]
            ax.bar(x + i * width, values, width, label=metric.capitalize(), 
                  color=colors[i], alpha=0.7)
        
        ax.set_xlabel('Canais', color='white')
        ax.set_ylabel('Valores', color='white')
        ax.set_title('Estatísticas do Histograma', color='white')
        ax.set_xticks(x + width)
        ax.set_xticklabels(channels)
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.tick_params(colors='white')
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def clear(self):
        """Limpa o canvas"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor('#1e1e1e')
        ax.text(0.5, 0.5, 'Canvas limpo', 
               horizontalalignment='center', verticalalignment='center',
               transform=ax.transAxes, color='white')
        self.canvas.draw()
    
    def save_plot(self, filename):
        """Salva o plot atual"""
        try:
            self.figure.savefig(filename, facecolor='#2d2d2d', edgecolor='none')
            return True
        except Exception as e:
            print(f"Erro ao salvar plot: {e}")
            return False
    
    def get_frame(self):
        """Retorna o frame principal"""
        return self.frame
    
    def pack(self, **kwargs):
        """Pack do frame principal"""
        self.frame.pack(**kwargs)
    
    def grid(self, **kwargs):
        """Grid do frame principal"""
        self.frame.grid(**kwargs)
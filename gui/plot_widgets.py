from PySide6.QtWidgets import QWidget,QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg,NavigationToolbar2QT
class PlotWidget(QWidget):
 def __init__(self,figure,parent=None):
  super().__init__(parent); self.setStyleSheet("background:#171c25;"); layout=QVBoxLayout(self); layout.setContentsMargins(0,0,0,0)
  self.canvas=FigureCanvasQTAgg(figure); self.canvas.setStyleSheet("background:#171c25;"); self.toolbar=NavigationToolbar2QT(self.canvas,self)
  self.toolbar.setStyleSheet("QToolBar{background:#202733;border:0;} QToolButton{color:#e7edf5;background:transparent;padding:4px;} QToolButton:hover{background:#344254;}")
  layout.addWidget(self.toolbar); layout.addWidget(self.canvas); self.canvas.draw()

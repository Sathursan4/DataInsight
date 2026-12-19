from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QScrollArea,QFrame,QGridLayout,QSizePolicy
from PySide6.QtCore import Qt
from gui.plot_widgets import PlotWidget
from backend.visualizations import make_figure
META={"Sales Performance":("↗","Track sales movement, daily trends and transaction values."),"Product Performance":("▥","Compare product lines and understand their contribution."),"Branch & Location":("⌖","Explore differences between branches and product mix."),"Customer Analysis":("◎","Understand customer types, spending and customer mix."),"Payment Analysis":("◇","See how customers pay and compare payment channels."),"Customer Satisfaction":("☆","Explore customer ratings and satisfaction patterns.")}
class DashboardPage(QWidget):
 def __init__(self,on_new_analysis,parent=None):
  super().__init__(parent); self.on_new_analysis=on_new_analysis; self.plot_widgets=[]; self.setObjectName("DashboardPage")
  r=QVBoxLayout(self); r.setContentsMargins(28,20,28,22); r.setSpacing(13)
  h=QHBoxLayout(); b=QLabel("DataInsight"); b.setObjectName("Brand"); n=QPushButton("＋  Start New Analysis"); n.setObjectName("NewAnalysisButton"); n.clicked.connect(on_new_analysis); h.addWidget(b); h.addStretch(); h.addWidget(n); r.addLayout(h)
  t=QLabel("Interactive & effortless business analytics"); t.setObjectName("DashboardHero"); s=QLabel("Explore the story behind your data. Discover useful patterns across six business areas."); s.setObjectName("HeroSubtitle"); r.addWidget(t); r.addWidget(s)
  self.kpi=QLabel(); self.kpi.setObjectName("KpiText"); k=QFrame(); k.setObjectName("KpiPanel"); kl=QHBoxLayout(k); kl.setContentsMargins(15,12,15,12); kl.addWidget(self.kpi); r.addWidget(k)
  self.scroll=QScrollArea(); self.scroll.setWidgetResizable(True); self.scroll.setFrameShape(QFrame.Shape.NoFrame); self.content=QWidget(); self.content.setObjectName("DashboardContent"); self.content_layout=QVBoxLayout(self.content); self.content_layout.setContentsMargins(0,5,0,12); self.content_layout.setSpacing(16); self.content_layout.setAlignment(Qt.AlignmentFlag.AlignTop); self.scroll.setWidget(self.content); r.addWidget(self.scroll,1)
  f=QLabel("DataInsight presents patterns in your data — business decisions remain yours."); f.setObjectName("FooterText"); f.setAlignment(Qt.AlignmentFlag.AlignCenter); r.addWidget(f)
 def show_results(self,df,kpis,groups):
  self.clear_results(); sales="—" if kpis["Total sales"] is None else f'{kpis["Total sales"]:,.2f}'; avg="—" if kpis["Average transaction"] is None else f'{kpis["Average transaction"]:,.2f}'
  self.kpi.setText(f'ROWS  {kpis["Rows"]:,}     |     TRANSACTIONS  {kpis["Transactions"]:,}     |     TOTAL SALES  {sales}     |     AVERAGE TRANSACTION  {avg}')
  for name,info in groups.items():
   icon,desc=META.get(name,("•","Explore this analysis section.")); sec=QFrame(); sec.setObjectName("GroupSection"); sl=QVBoxLayout(sec); sl.setContentsMargins(15,13,15,15); sl.setSpacing(10)
   hr=QHBoxLayout(); ic=QLabel(icon); ic.setObjectName("GroupIcon"); hd=QLabel(name); hd.setObjectName("GroupTitle"); st=QLabel(f'{info["status"]} · {info["available_count"]}/{info["total_count"]} charts'); st.setObjectName("GroupStatus"); hr.addWidget(ic); hr.addWidget(hd); hr.addStretch(); hr.addWidget(st); sl.addLayout(hr)
   de=QLabel(desc); de.setObjectName("GroupDescription"); sl.addWidget(de); charts=[c for c in info["charts"] if c["available"]]
   if not charts:
    e=QLabel("Not enough relevant data to display this section yet."); e.setObjectName("EmptySection"); e.setWordWrap(True); sl.addWidget(e)
   else:
    host=QWidget(); grid=QGridLayout(host); grid.setContentsMargins(0,0,0,0); grid.setHorizontalSpacing(12); grid.setVerticalSpacing(12)
    for i,ch in enumerate(charts):
     card=QFrame(); card.setObjectName("ChartCard"); cl=QVBoxLayout(card); cl.setContentsMargins(10,9,10,10); ct=QLabel(ch["title"]); ct.setObjectName("ChartTitle"); cl.addWidget(ct)
     plot=PlotWidget(make_figure(df,ch["key"])); plot.setMinimumHeight(330); plot.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Expanding); cl.addWidget(plot); grid.addWidget(card,i//2,i%2); self.plot_widgets.append(plot)
    sl.addWidget(host)
    if len(charts)<len(info["charts"]):
     note=QLabel("Some charts were skipped because required columns or data were unavailable."); note.setObjectName("SkippedNote"); sl.addWidget(note)
   self.content_layout.addWidget(sec)
  self.content_layout.addStretch(1)
 def clear_results(self):
  self.plot_widgets.clear()
  while self.content_layout.count():
   item=self.content_layout.takeAt(0); w=item.widget()
   if w is not None:w.deleteLater()

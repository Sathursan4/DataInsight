from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QFileDialog,QFrame,QMessageBox
from PySide6.QtCore import Qt
from utils.column_mapping import SUPPORTED_COLUMNS
class UploadPage(QWidget):
 def __init__(self,on_analyse,parent=None):
  super().__init__(parent); self.on_analyse=on_analyse; self.selected_path=None; self.setObjectName("UploadPage")
  o=QVBoxLayout(self); o.setContentsMargins(38,24,38,26); o.setSpacing(16)
  h=QHBoxLayout(); b=QLabel("DataInsight"); b.setObjectName("Brand"); tag=QLabel("RETAIL ANALYTICS"); tag.setObjectName("Tag"); h.addWidget(b); h.addStretch(); h.addWidget(tag); o.addLayout(h)
  t=QLabel("Understand Your Business Data"); t.setObjectName("HeroTitle"); t.setAlignment(Qt.AlignmentFlag.AlignCenter)
  s=QLabel("Upload your sales CSV and explore interactive business analytics."); s.setObjectName("HeroSubtitle"); s.setAlignment(Qt.AlignmentFlag.AlignCenter); o.addWidget(t); o.addWidget(s)
  panel=QFrame(); panel.setObjectName("UploadPanel"); pl=QVBoxLayout(panel); pl.setContentsMargins(20,16,20,16); pl.setSpacing(7)
  for text,name in [("⇧","UploadIcon"),("Choose your CSV file","UploadTitle"),("Browse your computer for a CSV file","MutedText"),("CSV ONLY","Chip")]:
   x=QLabel(text); x.setObjectName(name); x.setAlignment(Qt.AlignmentFlag.AlignCenter); pl.addWidget(x)
  self.file_label=QLabel(""); self.file_label.setObjectName("SelectedFile"); self.file_label.setAlignment(Qt.AlignmentFlag.AlignCenter); pl.addWidget(self.file_label)
  browse=QPushButton("Browse CSV"); browse.setObjectName("BrowseButton"); browse.clicked.connect(self.browse_file); pl.addWidget(browse,0,Qt.AlignmentFlag.AlignCenter); o.addWidget(panel)
  privacy=QLabel("ⓘ   Your original file will not be modified."); privacy.setObjectName("PrivacyNote"); privacy.setAlignment(Qt.AlignmentFlag.AlignCenter); o.addWidget(privacy)
  line=QFrame(); line.setFrameShape(QFrame.Shape.HLine); line.setObjectName("SectionDivider"); o.addWidget(line)
  r=QHBoxLayout(); a=QLabel("CSV format requirements"); a.setObjectName("SectionTitle"); c=QLabel(f"{len(SUPPORTED_COLUMNS)} supported columns"); c.setObjectName("BlueChip"); r.addWidget(a); r.addStretch(); r.addWidget(c); o.addLayout(r)
  d=QLabel("Use our sample CSV to see the expected column names, data types and example rows."); d.setObjectName("MutedText"); d.setWordWrap(True); o.addWidget(d)
  tr=QHBoxLayout(); tl=QLabel("▦   Download sample CSV template"); tl.setObjectName("TemplateLabel"); tb=QPushButton("↓  Download"); tb.setObjectName("TemplateButton"); tb.clicked.connect(self.save_template); tr.addWidget(tl); tr.addStretch(); tr.addWidget(tb); o.addLayout(tr)
  o.addStretch(1); self.status=QLabel("Select a CSV file to get started."); self.status.setObjectName("StatusText"); self.status.setAlignment(Qt.AlignmentFlag.AlignCenter); o.addWidget(self.status)
  self.analyse_btn=QPushButton("Analyse My Data  →"); self.analyse_btn.setObjectName("AnalyseButton"); self.analyse_btn.setEnabled(False); self.analyse_btn.clicked.connect(self.start_analysis); o.addWidget(self.analyse_btn)
  f=QLabel("Your data stays on your computer."); f.setObjectName("FooterText"); f.setAlignment(Qt.AlignmentFlag.AlignCenter); o.addWidget(f)
 def browse_file(self):
  path,_=QFileDialog.getOpenFileName(self,"Select CSV file","","CSV files (*.csv)")
  if path:
   self.selected_path=path; self.file_label.setText(path.replace("\\\\","/").split("/")[-1]); self.status.setText("CSV selected — you're ready to analyse."); self.analyse_btn.setEnabled(True)
 def start_analysis(self):
  if self.selected_path: self.analyse_btn.setEnabled(False); self.status.setText("Preparing your dashboard…"); self.on_analyse(self.selected_path)
 def set_error(self,message):
  self.analyse_btn.setEnabled(True); self.status.setText("We couldn't read that CSV. Please check the file."); QMessageBox.warning(self,"Unable to analyse CSV",message)
 def reset(self):
  self.selected_path=None; self.file_label.setText(""); self.status.setText("Select a CSV file to get started."); self.analyse_btn.setEnabled(False)
 def save_template(self):
  path,_=QFileDialog.getSaveFileName(self,"Save sample CSV template","datainsight_sample_template.csv","CSV files (*.csv)")
  if not path:return
  import csv
  headers=list(SUPPORTED_COLUMNS.keys())
  rows=[
  ["INV-0001","A","Yangon","Member","Female","Health and beauty",74.69,7,26.14,548.97,"2019-01-05","13:08","Ewallet",522.83,4.7619,26.14,9.1],
  ["INV-0002","B","Mandalay","Normal","Male","Electronic accessories",15.28,5,3.82,80.22,"2019-01-06","10:20","Cash",76.40,4.7619,3.82,7.4],
  ["INV-0003","C","Naypyitaw","Member","Female","Food and beverages",46.33,3,6.95,145.94,"2019-01-07","16:45","Credit card",138.99,4.7619,6.95,8.0]]
  with open(path,"w",newline="",encoding="utf-8-sig") as f: w=csv.writer(f); w.writerow(headers); w.writerows(rows)
  QMessageBox.information(self,"Template created","Sample CSV template saved successfully.")

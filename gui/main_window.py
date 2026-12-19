from pathlib import Path
from PySide6.QtWidgets import QMainWindow, QStackedWidget, QMessageBox
from backend.data_loader import load_csv
from backend.data_validator import validate_dataframe
from backend.analysis import build_analysis
from gui.upload_page import UploadPage
from gui.dashboard_page import DashboardPage
from utils.file_manager import copy_to_session, remove_session, clean_stale_sessions

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DataInsight – Retail Business Performance Analyzer")
        self.resize(1180, 850)
        clean_stale_sessions()
        self.session_dir = None
        self.working_file = None
        self.df = None

        self.stack = QStackedWidget()
        self.upload_page = UploadPage(self.analyse_file)
        self.dashboard_page = DashboardPage(self.start_new_analysis)
        self.stack.addWidget(self.upload_page)
        self.stack.addWidget(self.dashboard_page)
        self.setCentralWidget(self.stack)
        self.setStyleSheet("""
        QMainWindow,QWidget#UploadPage,QWidget#DashboardPage,QWidget#DashboardContent{background:#08090c;color:#f4f5f7;font-family:"Segoe UI","Arial";}
        QLabel#Brand{color:#f5f7fa;font-size:22px;font-weight:750;}
        QLabel#Tag{color:#36d18b;background:#10271e;border:1px solid #194b35;border-radius:13px;padding:6px 12px;font-size:10px;font-weight:700;}
        QLabel#HeroTitle,QLabel#DashboardHero{color:#f5f5f7;font-size:27px;font-weight:700;}
        QLabel#HeroSubtitle{color:#b6bac3;font-size:14px;}
        QLabel#UploadIcon{color:#54d99c;font-size:32px;font-weight:700;}
        QLabel#UploadTitle{color:#f2f3f5;font-size:18px;font-weight:700;}
        QLabel#MutedText,QLabel#PrivacyNote{color:#a8adb7;font-size:13px;}
        QLabel#Chip{color:#e9eaf0;background:#20232a;border-radius:10px;padding:4px 12px;font-size:10px;font-weight:700;}
        QLabel#SelectedFile{color:#69dda9;font-size:12px;}
        QFrame#UploadPanel{background:#0b0d11;border:1px dashed #555b67;border-radius:14px;}
        QPushButton{border:0;border-radius:9px;padding:10px 16px;font-weight:650;}
        QPushButton#BrowseButton,QPushButton#AnalyseButton,QPushButton#NewAnalysisButton{color:#06130d;background:#43d391;}
        QPushButton#BrowseButton:hover,QPushButton#AnalyseButton:hover,QPushButton#NewAnalysisButton:hover{background:#69e2a8;}
        QPushButton#TemplateButton{color:#78baff;background:#101f31;border:1px solid #1d3c5b;}
        QPushButton#TemplateButton:hover{background:#18304a;}
        QPushButton#AnalyseButton{font-size:14px;padding:13px;} QPushButton#AnalyseButton:disabled{color:#777d87;background:#171a20;}
        QLabel#SectionTitle{color:#f1f2f4;font-size:17px;font-weight:700;}
        QLabel#BlueChip{color:#75baff;background:#102239;border-radius:11px;padding:6px 12px;font-weight:650;}
        QLabel#TemplateLabel{color:#e4e6eb;font-size:14px;font-weight:600;}
        QLabel#StatusText{color:#80dcb0;font-size:12px;} QLabel#FooterText{color:#777f8b;font-size:11px;}
        QFrame#SectionDivider{background:#242831;max-height:1px;}
        QFrame#KpiPanel{background:#11151c;border:1px solid #252c37;border-radius:11px;} QLabel#KpiText{color:#cbd5e1;font-size:12px;font-weight:650;}
        QFrame#GroupSection{background:#101319;border:1px solid #262d38;border-radius:13px;}
        QLabel#GroupIcon{color:#43d391;font-size:21px;min-width:28px;} QLabel#GroupTitle{color:#f4f5f7;font-size:18px;font-weight:700;}
        QLabel#GroupStatus{color:#67dca5;background:#10251c;border-radius:10px;padding:5px 9px;font-size:11px;}
        QLabel#GroupDescription{color:#9ca5b2;font-size:12px;} QFrame#ChartCard{background:#171c25;border:1px solid #2a3340;border-radius:10px;}
        QLabel#ChartTitle{color:#e9edf3;font-size:13px;font-weight:650;}
        QLabel#EmptySection{color:#b4a17b;background:#211d16;border:1px solid #423723;border-radius:8px;padding:18px;}
        QLabel#SkippedNote{color:#8d97a5;font-size:11px;} QScrollArea{border:0;background:transparent;}
        QScrollBar:vertical{background:#101319;width:10px;margin:0;} QScrollBar::handle:vertical{background:#394454;border-radius:5px;min-height:24px;}
        QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical{height:0;}
        """)

    def analyse_file(self, source_path):
        try:
            self.session_dir, self.working_file = copy_to_session(source_path)
            raw = load_csv(self.working_file)
            validation = validate_dataframe(raw)
            self.df, kpis, groups = build_analysis(raw)
            self.dashboard_page.show_results(self.df, kpis, groups)
            self.stack.setCurrentWidget(self.dashboard_page)
            self.statusBar().showMessage(
                f'Loaded {validation["row_count"]:,} rows · '
                f'{len(validation["recognized_columns"])} supported columns recognized'
            )
        except Exception as exc:
            remove_session(self.session_dir)
            self.session_dir = self.working_file = None
            self.upload_page.set_error(str(exc))

    def start_new_analysis(self):
        self.dashboard_page.clear_results()
        self.df = None
        remove_session(self.session_dir)
        self.session_dir = self.working_file = None
        self.upload_page.reset()
        self.stack.setCurrentWidget(self.upload_page)

    def closeEvent(self, event):
        self.dashboard_page.clear_results()
        self.df = None
        remove_session(self.session_dir)
        event.accept()

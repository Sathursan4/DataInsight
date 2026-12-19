# 📊 DataInsight – Retail Business Performance Analyzer

**A Python desktop application for exploring retail business data through interactive visualizations and meaningful analytics.**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/PySide6-GUI-green" alt="PySide6">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy" alt="NumPy">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557c" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Seaborn-Statistical%20Visualization-blue" alt="Seaborn">
</p>

---

## 💡 Project Overview

DataInsight is a Python-based desktop application developed to make retail business data easier to understand.

Users can upload their own CSV datasets and explore sales trends, product performance, customer behaviour, branch comparisons, payment patterns, and customer satisfaction through interactive visualizations.

**DataInsight transforms raw retail data into clear visual insights, helping users understand their business performance.**

## 🎯 Project Features

| Feature                    | DataInsight's Approach                                       |
| -------------------------- | ------------------------------------------------------------ |
| CSV Data Upload            | Upload datasets directly from your computer.                 |
| Data Validation            | Checks uploaded data before analysis.                        |
| Automatic Column Detection | Identifies supported columns in the uploaded dataset.        |
| Interactive Analytics      | Explore data through different chart types.                  |
| Six Analytics Categories   | Organizes visualizations into meaningful business sections.  |
| Temporary File Management  | Processes temporary copies without modifying original files. |

## 📈 Business Analytics & Visualizations

DataInsight organizes its visualizations into six categories:

1. **Sales Performance** – Daily and monthly sales trends, transaction value distribution.
2. **Product Performance** – Product-line sales comparisons, sales share, and transaction distributions.
3. **Branch & Location** – Branch sales comparisons, product-line heatmaps, and transaction distributions.
4. **Customer Analysis** – Customer types, spending distributions, and gender comparisons.
5. **Payment Analysis** – Payment method distribution and sales comparisons across branches.
6. **Customer Satisfaction** – Rating distributions and ratings by product line.

The application generates visualizations based on the available columns in the uploaded dataset. If the required data is unavailable, it displays an appropriate message instead of generating an invalid chart.

## 🖥️ Graphical User Interface

DataInsight provides a simple desktop interface for uploading datasets and exploring analytics.

### 1. Data Upload Interface

![File Upload Interface](assets/upload_interface.png)


### 2. Interactive Analytics Dashboard

![Analysis Dashboard Interface](assets/analytics_dashboard.png)

## 🛠️ Technologies & Skills

| Technology | Application |
|---|---|
| Python | Backend logic and application development |
| PySide6 | Desktop GUI development |
| Pandas | Data loading, cleaning, and manipulation |
| NumPy | Numerical operations and data processing |
| Matplotlib | Interactive data visualization |
| Seaborn | Statistical data visualization |
| Software Design | Modular architecture and GUI–backend separation |

## 📁 Project Structure

```text
DataInsight/
├── main.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── upload_interface.png
│   └── analytics_dashboard.png
│
├── gui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── upload_page.py
│   ├── dashboard_page.py
│   └── plot_widgets.py
│
├── backend/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_validator.py
│   ├── analysis.py
│   └── visualizations.py
│
├── utils/
│   ├── __init__.py
│   ├── file_manager.py
│   └── column_mapping.py
│
└── data/
    ├── sample_supermarket_sales.csv
    └── session_uploads/
        └── .gitkeep
```

- `main.py` – Application entry point.
- `assets/` – Application screenshots used in the README.
- `gui/` – Desktop interface and chart display components.
- `backend/` – Data loading, validation, analysis, and visualization logic.
- `utils/` – File management and supported-column definitions.
- `data/` – Sample dataset and temporary upload storage.

## 🚀 Running the Application

**Requirements:** Python 3.9 or later.

### 1. Clone the Repository

```bash
git clone GITHUB_REPOSITORY_URL
cd DataInsight
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python main.py
```

## 📂 Sample Dataset

A sample supermarket sales CSV dataset is included in the `data/` directory for testing the application.

Users can also download the CSV template directly from the upload interface to understand the supported column names and expected data format.

## ⚠️ Limitations

- The first version supports predefined column names with case-insensitive matching.
- Each visualization requires specific columns and sufficient valid data.
- Some charts require multiple categories, distinct dates, or variation in numerical values.
- The application presents data insights and comparisons; it does not make business decisions or provide automatic recommendations.
- The accuracy of the visualizations depends on the quality and correctness of the uploaded dataset.

## 🔒 Temporary File Management

- Uploaded CSV files are copied into temporary session storage.
- Original user files are never modified.
- Temporary copies are removed when a new analysis starts or the application closes.
- Stale session files are cleaned up when the application launches again after an unexpected shutdown.
- Temporary session data is excluded from Git tracking.

## 🎬 Project Demonstration

[▶️ Watch the DataInsight demonstration on YouTube](https://youtu.be/Jx50mMNuep0)

## 🎓 Academic Background

This project was developed to apply practical skills gained through Python programming and data analysis learning.

- Completed Kaggle Learn studies in data visualization.
- Applied NumPy, Pandas, Matplotlib, and Seaborn concepts to a practical data analytics application.
- Developed a desktop GUI using PySide6.

**Learning Certificates:**

🏅 **[View Kaggle – Data Visualization Certificate](https://www.kaggle.com/learn/certification/sathursanbalendran/pandas)**<br>
🏅 **[View Kaggle – Pandas Certificate](https://www.kaggle.com/learn/certification/sathursanbalendran/data-visualization)**

---

<p align="center">   <strong>📊 DataInsight — Making business data easier to understand.</strong> </p>

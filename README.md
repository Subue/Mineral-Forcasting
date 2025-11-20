<div align="center">

# 🪨 Mineral Forecasting Dashboard

### **Advanced Time Series Forecasting for 30+ Minerals Using ARIMA, LSTM, and Hybrid Models**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive-orange.svg)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)](https://github.com/Subue/Mineral-Forcasting)

**A powerful web-based dashboard for forecasting mineral import values using state-of-the-art machine learning models**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Demo](#-demo) • [Contributing](#-contributing)

---

</div>

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Data Sources](#-data-sources)
- [Forecasting Models](#-forecasting-models)
- [Screenshots](#-screenshots)
- [API Documentation](#-api-documentation)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 🎯 Overview

The **Mineral Forecasting Dashboard** is an intelligent web application designed to predict future mineral import values using advanced time series forecasting techniques. The system analyzes historical trade data for **30+ minerals** and generates accurate forecasts using three different models:

- **ARIMA** (AutoRegressive Integrated Moving Average)
- **LSTM** (Long Short-Term Memory Neural Networks)
- **Hybrid Model** (Combined approach for optimal accuracy)

### Key Highlights

✨ **Interactive Visualizations** - Real-time, interactive charts powered by Plotly  
📊 **Multi-Model Comparison** - Compare forecasts from different algorithms side-by-side  
🌐 **Web-Based Interface** - Beautiful, responsive dashboard accessible from any browser  
📈 **Historical Analysis** - View historical trends alongside future predictions  
🔍 **Mineral-Specific Insights** - Detailed analysis for each mineral type  

---

## ✨ Features

### 🎨 User Interface
- **Modern, Responsive Design** - Beautiful UI with gradient backgrounds and smooth animations
- **Interactive Dropdown Selection** - Easy mineral selection from a comprehensive list
- **Real-Time Updates** - Instant visualization updates when selecting different minerals
- **Mobile-Friendly** - Optimized for all device sizes

### 📊 Data Visualization
- **Interactive Line Charts** - Zoom, pan, and hover for detailed insights
- **Historical Trend Analysis** - View past performance patterns
- **Forecast Comparison** - Compare ARIMA, LSTM, and Hybrid predictions
- **Data Tables** - Detailed tabular data with sorting capabilities

### 🤖 Machine Learning
- **ARIMA Forecasting** - Statistical time series model for trend analysis
- **LSTM Neural Networks** - Deep learning approach for complex pattern recognition
- **Hybrid Model** - Best-of-both-worlds approach combining statistical and neural methods
- **Multi-Year Projections** - Forecasts extending to 2027 and beyond

### 📁 Data Management
- **30+ Minerals Coverage** - Comprehensive mineral database
- **Historical Data** - Years of import/export records
- **Dependency Analysis** - Mineral dependency ratio calculations
- **CSV Data Export** - Easy data export capabilities

---

## 🛠 Technologies Used

### Backend
- **Python 3.8+** - Core programming language
- **Flask 2.0+** - Lightweight web framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing

### Frontend
- **HTML5** - Modern markup
- **CSS3** - Advanced styling with animations
- **JavaScript** - Interactive functionality
- **Plotly.js** - Interactive data visualization

### Data Science & ML
- **Plotly Express** - Statistical visualization
- **ARIMA** - Time series forecasting
- **LSTM** - Deep learning models
- **Scikit-learn** - Machine learning utilities

### Data Format
- **CSV** - Data storage and exchange

---

## 📦 Installation

### Prerequisites

Make sure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning the repository)

### Step-by-Step Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Subue/Mineral-Forcasting.git
   cd Mineral-Forcasting
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install flask pandas plotly
   ```

   Or install from requirements.txt (if available):
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Data Files**
   Ensure the following CSV files are in the project root:
   - `master_ALL_30_MINERALS.csv`
   - `mineral_dependency_report.csv`
   - `final_forecast_comparison.csv`

5. **Run the Application**
   ```bash
   python f5.py
   ```

6. **Access the Dashboard**
   Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

---

## 🚀 Usage

### Starting the Application

1. **Activate Virtual Environment** (if using one)
   ```bash
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

2. **Run the Flask App**
   ```bash
   python f5.py
   ```

3. **Open in Browser**
   - The app will start on `http://localhost:5000`
   - You'll see a message: `Running on http://127.0.0.1:5000`

### Using the Dashboard

1. **Select a Mineral**
   - Use the dropdown menu to select from available minerals
   - Options include: Graphite, Silicon_Quartz, Phosphorous, and 27+ more

2. **Generate Report**
   - Click the "Generate Report" button
   - View the interactive forecast chart
   - Examine the detailed forecast table

3. **Interact with Visualizations**
   - **Zoom**: Click and drag to zoom into specific time periods
   - **Pan**: Click and drag to move around the chart
   - **Hover**: Hover over data points to see exact values
   - **Legend**: Click legend items to show/hide specific forecast models

4. **Analyze Data**
   - Compare historical trends (blue line)
   - Review ARIMA forecasts (red dashed line)
   - Examine LSTM predictions (green dotted line)
   - Evaluate Hybrid model results (orange long-dashed line)

### Example Workflow

```
1. Launch application → python f5.py
2. Open browser → http://localhost:5000
3. Select "Graphite" from dropdown
4. Click "Generate Report"
5. Analyze the forecast chart and table
6. Compare different forecast models
7. Select another mineral to explore
```

---

## 📁 Project Structure

```
Mineral-Forcasting/
│
├── f5.py                          # Main Flask application
├── templates/
│   └── index.html                 # Web interface template
│
├── master_ALL_30_MINERALS.csv     # Historical mineral trade data
├── mineral_dependency_report.csv  # Mineral dependency analysis
├── final_forecast_comparison.csv  # Forecast results (ARIMA, LSTM, Hybrid)
│
├── README.md                      # This file
└── .gitignore                     # Git ignore rules
```

### File Descriptions

- **`f5.py`**: Main Flask application with routing, data loading, and visualization logic
- **`templates/index.html`**: HTML template with styling and interactive elements
- **`master_ALL_30_MINERALS.csv`**: Historical import/export data for 30+ minerals
- **`mineral_dependency_report.csv`**: Dependency ratios and trade analysis
- **`final_forecast_comparison.csv`**: Pre-computed forecasts from all three models

---

## 📊 Data Sources

### Data Files

1. **Master Mineral Data** (`master_ALL_30_MINERALS.csv`)
   - Contains historical trade data from 2018-2024
   - Includes: HS Codes, Commodity names, Import/Export values, Growth percentages
   - Format: CSV with columns: `HSFolder`, `TradeType`, `Year`, `HSCode`, `Commodity`, `Value_USD_Million`, `Growth_Percent`

2. **Dependency Report** (`mineral_dependency_report.csv`)
   - Mineral dependency analysis
   - Dependency ratio calculations
   - Trade balance insights

3. **Forecast Comparison** (`final_forecast_comparison.csv`)
   - Pre-computed forecasts for 2025-2027
   - Three model outputs: ARIMA, LSTM, Hybrid
   - Format: `Mineral`, `Year`, `ARIMA_Forecast`, `LSTM_Forecast`, `Hybrid_Forecast`

### Supported Minerals

The dashboard supports forecasting for **30+ minerals**, including:
- Graphite
- Silicon Quartz
- Phosphorous
- And 27+ more minerals...

---

## 🤖 Forecasting Models

### 1. ARIMA Model
**AutoRegressive Integrated Moving Average**

- **Type**: Statistical time series model
- **Best For**: Linear trends and seasonal patterns
- **Advantages**: Interpretable, fast, good for short-term forecasts
- **Visualization**: Red dashed line

### 2. LSTM Model
**Long Short-Term Memory Neural Network**

- **Type**: Deep learning recurrent neural network
- **Best For**: Complex non-linear patterns and long-term dependencies
- **Advantages**: Captures complex relationships, adapts to patterns
- **Visualization**: Green dotted line

### 3. Hybrid Model
**Combined ARIMA + LSTM**

- **Type**: Ensemble approach
- **Best For**: Optimal accuracy by combining strengths of both models
- **Advantages**: Reduces individual model weaknesses, improved reliability
- **Visualization**: Orange long-dashed line

### Model Selection Guide

| Scenario | Recommended Model |
|----------|-------------------|
| Short-term forecasts (1-2 years) | ARIMA |
| Complex patterns, long-term | LSTM |
| Maximum accuracy | Hybrid |
| Quick analysis | ARIMA |
| Deep pattern recognition | LSTM |

---

## 📸 Screenshots

### Dashboard Interface
```
┌─────────────────────────────────────────────────┐
│  🪨 Mineral Forecast Dashboard                  │
├─────────────────────────────────────────────────┤
│  Select Mineral: [Graphite ▼] [Generate Report]│
├─────────────────────────────────────────────────┤
│  📊 Interactive Forecast Chart                   │
│  [Historical Data + 3 Forecast Models]          │
├─────────────────────────────────────────────────┤
│  📋 Forecast Data Table                         │
│  [Year | ARIMA | LSTM | Hybrid]                │
└─────────────────────────────────────────────────┘
```

### Features Showcase

- **Interactive Charts**: Zoom, pan, and explore data points
- **Model Comparison**: Side-by-side forecast visualization
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-Time Updates**: Instant visualization when selecting minerals

---

## 🔌 API Documentation

### Routes

#### `GET /`
- **Description**: Main dashboard page
- **Returns**: HTML page with mineral selection form

#### `POST /`
- **Description**: Process mineral selection and generate forecast
- **Parameters**: 
  - `mineral_select` (form data): Selected mineral name
- **Returns**: HTML page with forecast visualization and data table

### Data Endpoints

The application loads data from CSV files at startup:
- Historical data: `master_ALL_30_MINERALS.csv`
- Forecasts: `final_forecast_comparison.csv`
- Dependencies: `mineral_dependency_report.csv`

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### How to Contribute

1. **Fork the Repository**
   ```bash
   git fork https://github.com/Subue/Mineral-Forcasting.git
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```

3. **Make Your Changes**
   - Follow Python PEP 8 style guidelines
   - Add comments for complex logic
   - Update documentation as needed

4. **Commit Your Changes**
   ```bash
   git commit -m "Add some AmazingFeature"
   ```

5. **Push to Branch**
   ```bash
   git push origin feature/AmazingFeature
   ```

6. **Open a Pull Request**
   - Describe your changes
   - Reference any related issues
   - Add screenshots if UI changes

### Contribution Ideas

- 🐛 Bug fixes
- ✨ New features (additional forecasting models)
- 📊 Enhanced visualizations
- 📝 Documentation improvements
- 🧪 Test coverage
- 🌐 Multi-language support
- 📱 Mobile app version

### Code Style

- Use meaningful variable names
- Add docstrings to functions
- Follow PEP 8 guidelines
- Keep functions focused and modular

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Project Maintainer**: Subue

- **GitHub**: [@Subue](https://github.com/Subue)
- **Repository**: [Mineral-Forcasting](https://github.com/Subue/Mineral-Forcasting)

### Support

- 🐛 **Bug Reports**: [Open an Issue](https://github.com/Subue/Mineral-Forcasting/issues)
- 💡 **Feature Requests**: [Suggest a Feature](https://github.com/Subue/Mineral-Forcasting/issues/new)
- 📖 **Documentation**: Check this README or project wiki

---

## 🌟 Acknowledgments

- **Plotly** - For amazing interactive visualization capabilities
- **Flask** - For the lightweight and flexible web framework
- **Pandas** - For powerful data manipulation tools
- **Open Source Community** - For inspiration and support

---

## 📈 Roadmap

### Upcoming Features

- [ ] Real-time data updates
- [ ] Export forecasts to PDF/Excel
- [ ] Additional forecasting models (Prophet, XGBoost)
- [ ] User authentication and saved preferences
- [ ] API endpoints for programmatic access
- [ ] Docker containerization
- [ ] Cloud deployment guides
- [ ] Performance optimization
- [ ] Unit and integration tests
- [ ] CI/CD pipeline

### Version History

- **v1.0.0** (Current) - Initial release with ARIMA, LSTM, and Hybrid models
- **v0.1.0** - Basic Flask app with single model forecasting

---

<div align="center">

### ⭐ If you find this project useful, please consider giving it a star!

**Made with ❤️ for the data science and mineral trading community**

[⬆ Back to Top](#-mineral-forecasting-dashboard)

</div>


# AI-Powered SIEM: Machine Learning Security Anomaly Detection

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An intelligent Security Information and Event Management (SIEM) system that combines machine learning anomaly detection with AI-powered security analysis. This tool automatically identifies suspicious login patterns and generates actionable security reports with expert recommendations.

## 🚀 Features

- **🔍 Intelligent Anomaly Detection**: Uses Isolation Forest ML algorithm to identify unusual login patterns
- **📊 Automated Severity Classification**: Categorizes threats as HIGH, MEDIUM, or LOW based on anomaly scores
- **🤖 AI-Powered Analysis**: Leverages Google Gemini AI to provide detailed security analysis and remediation recommendations
- **📈 Data Visualization**: Generates visual plots showing login attempts and detected anomalies
- **💾 Comprehensive Output**: Exports results in multiple formats (CSV, JSON, PNG)
- **⚡ Real-time Processing**: Efficiently processes authentication logs with time-based aggregation

## 📋 Table of Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Output Files](#output-files)
- [Configuration](#configuration)
- [Example Usage](#example-usage)
- [Troubleshooting](#troubleshooting)

## 📦 Requirements

### Python Version
- **Python 3.8 or higher**

### Dependencies
```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
matplotlib>=3.4.0
google-genai>=1.0.0
```

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd SIEM
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install pandas numpy scikit-learn matplotlib google-genai
```

Or install from requirements file (if available):
```bash
pip install -r requirements.txt
```

### 5. Configure API Key

1. Create a file named `api_key.txt` in the project root directory
2. Add your Google Gemini API key (one line, no extra spaces or quotes)
3. **Important**: Add `api_key.txt` to `.gitignore` to keep your key secure

```bash
echo "your-api-key-here" > api_key.txt
```

## 🚀 Quick Start

### 1. Prepare Your Log Data

Ensure you have a CSV file named `logs1.csv` in the project root with the following structure:

```csv
timestamp,level,message,user
2025-03-06 08:03:00,INFO,User login success,charlie
2025-03-06 08:05:00,INFO,User login success,charlie
2025-03-06 08:10:00,INFO,User login success,alice
...
```

**Required columns:**
- `timestamp`: Timestamp of the log entry (datetime format)
- `user`: Username associated with the login attempt

### 2. Run the SIEM Script

```bash
python SIEM.py
```

### 3. Review Results

All output files will be generated in the `results/` directory:
- CSV files with processed data and anomalies
- JSON file with AI-generated security reports
- PNG visualization of login patterns

## 📁 Project Structure

```
SIEM/
├── SIEM.py                                    # Main SIEM analysis script
├── logs1.csv                                  # Input: Authentication log data
├── api_key.txt                                 # Google Gemini API key (create this)
├── README.md                                   # This file
├── results/                                    # Output directory (auto-created)
│   ├── login_attempts_per_user_per_minute.csv # Aggregated login attempts
│   ├── detected_anomalies.csv                 # Anomalies detected by ML model
│   ├── login_counts_with_severity.csv         # Full analysis with severity scores
│   ├── ai_reports.json                        # AI-generated security reports
│   └── login_anomalies.png                    # Visualization plot
└── venv/                                       # Virtual environment (optional)
```

## 🔄 How It Works

### Workflow Pipeline

1. **📥 Data Ingestion**
   - Loads authentication logs from CSV file
   - Converts timestamps to datetime format
   - Validates data structure

2. **⏱️ Time Aggregation**
   - Groups login attempts by minute intervals
   - Counts login attempts per user per minute
   - Creates time-bucketed dataset for analysis

3. **🤖 Machine Learning Detection**
   - Trains Isolation Forest model (20% contamination rate)
   - Identifies anomalous login patterns
   - Calculates anomaly scores for each event

4. **⚠️ Severity Classification**
   - **HIGH**: Anomaly score < -0.1 (Critical threats)
   - **MEDIUM**: Anomaly score < 0 (Moderate threats)
   - **LOW**: Anomaly score ≥ 0 (Low priority)

5. **🎨 Visualization**
   - Generates plot showing login attempts over time
   - Highlights detected anomalies with scatter points
   - Saves visualization as PNG file

6. **🤖 AI Analysis**
   - Sends each anomaly to Google Gemini AI
   - Receives structured JSON analysis including:
     - Detailed threat analysis
     - Security impact assessment
     - Actionable remediation recommendations

7. **💾 Output Generation**
   - Saves all results to `results/` directory
   - Exports data in multiple formats (CSV, JSON, PNG)

## 📊 Output Files

### CSV Files

**`login_attempts_per_user_per_minute.csv`**
- Aggregated login attempts by user and minute
- Columns: `minute`, `user`, `login_attempts`

**`detected_anomalies.csv`**
- Filtered anomalies detected by ML model
- Contains only suspicious events (anomaly = -1)

**`login_counts_with_severity.csv`**
- Complete analysis results
- Columns: `minute`, `user`, `login_attempts`, `anomaly`, `anomaly_score`, `severity`

### JSON File

**`ai_reports.json`**
- Array of AI-generated security reports
- Each report contains:
  ```json
  {
    "alert": "Time: 2025-03-06 14:39:00, User: dave, Login attempts: 20, Severity: HIGH",
    "analysis": "Detailed security analysis explaining the threat...",
    "recommendation": "Step-by-step remediation recommendations..."
  }
  ```

### Visualization

**`login_anomalies.png`**
- High-resolution plot (300 DPI)
- Shows login attempts timeline
- Highlights anomalies with scatter points

## ⚙️ Configuration

### Anomaly Detection Parameters

Edit `SIEM.py` to customize detection sensitivity:

**Contamination Rate** (Line 62)
```python
model = IsolationForest(contamination=0.2, random_state=42)
```
- Lower values (0.1) = fewer anomalies detected (more strict)
- Higher values (0.3) = more anomalies detected (more sensitive)

**Severity Thresholds** (Lines 100-106)
```python
def severity(score):
    if score < -0.1:
        return "HIGH"
    elif score < 0:
        return "MEDIUM"
    else:
        return "LOW"
```
- Adjust thresholds to change severity classification

**AI Model** (Line 161)
```python
model = "gemini-2.5-flash"
```
- Change to other Gemini models if needed (e.g., "gemini-pro")

## 💡 Example Usage

### Basic Analysis
```bash
python SIEM.py
```

### Expected Output
```
Logs with time buckets:
[DataFrame output]

Login attempts per user per minute:
[DataFrame output]

Anomaly detection results:
[DataFrame with anomaly labels]

Detected Anomalies:
[Filtered anomalies]

AI Reports:
{
  "alert": "...",
  "analysis": "...",
  "recommendation": "..."
}

All AI reports saved to ai_reports.json
```

## 🔍 Troubleshooting

### Common Issues

**❌ `FileNotFoundError: logs1.csv`**
- **Solution**: Ensure `logs1.csv` exists in the project root directory
- Verify the file name matches exactly (case-sensitive)

**❌ `FileNotFoundError: api_key.txt`**
- **Solution**: Create `api_key.txt` in the project root
- Add your Google Gemini API key (one line, no quotes)

**❌ `ModuleNotFoundError`**
- **Solution**: Install missing dependencies
  ```bash
  pip install pandas numpy scikit-learn matplotlib google-genai
  ```

**❌ `PermissionError` when saving results**
- **Solution**: Ensure the `results/` directory exists or has write permissions
- The script will create the directory automatically if it doesn't exist

**❌ JSON parsing errors from AI**
- **Solution**: The script includes automatic fallback handling
- If JSON parsing fails, it creates a structured object with the raw response

**❌ API rate limiting or connection errors**
- **Solution**: Check your internet connection and API key validity
- Verify your Google Gemini API quota and billing status

## 🔒 Security Notes

- **Never commit `api_key.txt` to version control**
- Add `api_key.txt` to `.gitignore`
- Keep your API keys secure and rotate them regularly
- Review AI-generated recommendations before taking action

## 📝 Notes

- Requires active internet connection for AI analysis
- Google Gemini API calls may incur costs (check your usage limits)
- Visualization window must be closed manually to continue execution
- Ensure log CSV files are properly formatted with valid timestamps
- The `results/` directory is created automatically if it doesn't exist

## 🤝 Contributing

Contributions are welcome! Please feel free to submit:
- Bug reports
- Feature requests
- Pull requests
- Documentation improvements

## 📄 License

This project is provided as-is for educational and security analysis purposes.

## 🙏 Acknowledgments

- Built with [scikit-learn](https://scikit-learn.org/) for machine learning
- Powered by [Google Gemini](https://ai.google.dev/) for AI analysis
- Uses [pandas](https://pandas.pydata.org/) for data processing

---

**⚠️ Disclaimer**: This tool is for security analysis and educational purposes. Always verify AI-generated recommendations with security experts before implementing changes in production environments.

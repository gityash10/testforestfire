# 🔥 Fire Weather Index (FWI) Prediction System

## 📋 Overview

The **Fire Weather Index (FWI) Prediction System** is an advanced machine learning application designed to predict fire weather indices based on meteorological parameters. This system leverages statistical modeling to assess wildfire risk levels, providing valuable insights for fire management and prevention strategies.

Built with modern data science frameworks and web technologies, this application demonstrates the practical implementation of predictive analytics in environmental monitoring and disaster risk assessment.

---

## ✨ Key Features

- **Real-Time Prediction**: Generates FWI predictions based on user-provided meteorological inputs
- **Machine Learning Backend**: Trained on the Algerian Forest Fires Dataset for accurate forecasting
- **RESTful Web Interface**: Clean, responsive Flask-based web application
- **Data Preprocessing Pipeline**: Automated feature scaling using StandardScaler for optimal model performance
- **Production-Ready Design**: Error handling, input validation, and scalable architecture
- **Cross-Platform Deployment**: Compatible with various hosting environments

---

## 🧠 Technical Architecture

### Machine Learning Model
- **Algorithm**: Ridge Regression (L2 Regularization)
- **Feature Engineering**: StandardScaler normalization
- **Target Variable**: Fire Weather Index (FWI)
- **Training Dataset**: Algerian Forest Fires Dataset
- **Model Persistence**: Serialized using pickle for efficient deployment

### Technology Stack
- **Backend**: Python, Flask
- **ML Libraries**: Scikit-learn, NumPy, Pandas
- **Frontend**: HTML5, CSS3
- **Deployment**: WSGI-compatible servers

---

## 📊 Dataset Information

**Source**: Algerian Forest Fires Dataset  
**Features**: Temperature, Relative Humidity, Wind Speed, Rain, FFMC, DMC, DC, ISI, BUI  
**Target**: Fire Weather Index (FWI)

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation Steps

1. Clone the repository
```bash
git clone <repository-url>
cd "Project 1"
```

2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the application
```bash
python application.py
```

5. Access the web interface at `http://localhost:5000`

---


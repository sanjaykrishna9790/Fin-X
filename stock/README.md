# 📈 AI Stock Analysis Web Application

An educational web application for AI-driven stock market analysis with machine learning-based price predictions and trading signals.

## 🎯 Project Overview

This is a beginner-friendly academic project that demonstrates:
- **Stock Data Visualization**: 1-year price history charts
- **Machine Learning**: Linear Regression model for price prediction
- **AI Trading Signals**: Buy/Sell/Hold recommendations
- **Analysis History**: Track past analyses

**⚠️ DISCLAIMER**: This application is for **educational purposes only**. It does not provide financial advice and should not be used for actual investment decisions.

## ✨ Features

### 1. Simple Login
- Username-only authentication (no password required)
- Session management with localStorage

### 2. Stock Analysis
- Enter any stock symbol (Indian or US stocks)
- Fetch 1-year historical price data from Yahoo Finance
- Interactive price chart visualization
- ML-based next-day price prediction
- Buy/Sell/Hold signal with explanation

### 3. Analysis History
- View all past analyses
- Click to re-analyze any stock
- Track predictions and signals over time

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **yfinance** - Yahoo Finance API for stock data
- **pandas** - Data manipulation
- **scikit-learn** - Linear Regression ML model

### Frontend
- **HTML5/CSS3** - Structure and styling
- **JavaScript (Vanilla)** - Client-side logic
- **Chart.js** - Interactive charts

## 📁 Project Structure

```
stock/
├── backend/
│   ├── app.py                      # Flask application
│   ├── requirements.txt            # Python dependencies
│   ├── modules/
│   │   ├── data_fetcher.py        # Yahoo Finance data fetching
│   │   ├── ml_model.py            # Linear Regression model
│   │   ├── signal_generator.py    # Buy/Sell/Hold logic
│   │   └── history_manager.py     # History storage
│   └── data/
│       └── history.json           # Analysis history
└── frontend/
    ├── index.html                 # Login page
    ├── analyze.html               # Stock analysis page
    ├── history.html               # History page
    ├── styles.css                 # Styling
    └── script.js                  # JavaScript logic
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge)

### Step 1: Install Python Dependencies

```bash
# Navigate to backend directory
cd backend

# Install required packages
pip install -r requirements.txt
```

### Step 2: Start the Backend Server

```bash
# Make sure you're in the backend directory
python app.py
```

The server will start on **http://localhost:5000**

You should see:
```
🚀 AI STOCK ANALYSIS BACKEND
📚 Educational Stock Analysis with ML Prediction
🌐 Server starting on: http://localhost:5000
```

### Step 3: Open the Frontend

1. Open the `frontend` folder
2. Open `index.html` in your web browser
3. Or use a simple HTTP server:

```bash
# In the frontend directory
# Option 1: Using Python
python -m http.server 8000

# Option 2: Using Node.js (if installed)
npx http-server

# Then open http://localhost:8000 in your browser
```

## 📖 How to Use

### 1. Login
- Enter any username (e.g., "Student")
- Click "Start Analyzing Stocks"

### 2. Analyze a Stock

**Indian Stocks** (add `.NS` suffix for NSE):
- RELIANCE.NS - Reliance Industries
- TCS.NS - Tata Consultancy Services
- INFY.NS - Infosys
- HDFCBANK.NS - HDFC Bank

**US Stocks**:
- AAPL - Apple
- MSFT - Microsoft
- GOOGL - Google/Alphabet
- TSLA - Tesla

**Steps**:
1. Enter a stock symbol
2. Click "Analyze Stock"
3. Wait for data fetching and AI analysis (~5-10 seconds)
4. View:
   - 1-year price chart
   - Current price
   - Predicted next-day price
   - Buy/Sell/Hold signal with explanation

### 3. View History
- Click "History" in the navigation
- See all past analyses
- Click any row to re-analyze that stock

## 🤖 How the AI Works

### Data Collection
- Fetches 1 year of daily stock prices from Yahoo Finance
- Includes: Open, High, Low, Close, Volume

### Machine Learning Model
- **Algorithm**: Linear Regression (scikit-learn)
- **Features**: 
  - Last 5 days of closing prices
  - Average price
  - Price trend
  - Volatility (standard deviation)
- **Target**: Next day's closing price

### Signal Generation
- **BUY**: Predicted price increase > 2%
- **SELL**: Predicted price decrease > 2%
- **HOLD**: Price change within ±2%

Each signal includes a beginner-friendly explanation.

## 📊 Example Analysis Flow

```
User Input: AAPL
    ↓
Fetch Yahoo Finance Data (1 year)
    ↓
Train Linear Regression Model
    ↓
Predict Next-Day Price
    ↓
Generate Buy/Sell/Hold Signal
    ↓
Display Results + Save to History
```

## 🎓 Educational Value

This project demonstrates:
1. **Full-Stack Development**: Python backend + HTML/CSS/JS frontend
2. **REST API Design**: Clean API endpoints with JSON responses
3. **Machine Learning**: Real-world ML model application
4. **Data Visualization**: Interactive charts with Chart.js
5. **User Experience**: Beginner-friendly interface design
6. **Error Handling**: Graceful error messages
7. **Session Management**: Simple authentication

## ⚠️ Important Notes

### Limitations
- Predictions are based only on historical price patterns
- Does not account for news, fundamentals, or market sentiment
- Simple ML model - not suitable for real trading
- Free Yahoo Finance API may have rate limits

### Educational Purpose
This application is designed for:
- Learning web development
- Understanding ML basics
- Academic demonstrations
- Portfolio projects

**NOT** for:
- Real investment decisions
- Financial advice
- Production trading systems

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version (need 3.8+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### "No data found for symbol"
- Check stock symbol spelling
- For Indian stocks, use `.NS` suffix (e.g., RELIANCE.NS)
- For US stocks, use standard ticker (e.g., AAPL)

### "Cannot connect to server"
- Ensure backend is running on http://localhost:5000
- Check for port conflicts
- Check firewall settings

### CORS errors
- Make sure backend has Flask-CORS installed
- Check that frontend is accessing http://localhost:5000

## 👥 Credits

**Developed for**: Academic Mini-Project  
**Purpose**: Educational Demonstration  
**Technologies**: Python, Flask, scikit-learn, Yahoo Finance API, Chart.js

## 📝 License

This is an educational project. Feel free to use and modify for learning purposes.

---

**Remember**: Always do your own research before making any investment decisions. This tool is for learning only! 🎓

# 🚀 Quick Start Guide

## Start the Application

### Step 1: Open Terminal in Backend Folder
```bash
cd c:\Users\Shanmuga priya\OneDrive\Desktop\stock\backend
```

### Step 2: Start Flask Server
```bash
python app.py
```

You should see:
```
🚀 AI STOCK ANALYSIS BACKEND
📚 Educational Stock Analysis with ML Prediction
🌐 Server starting on: http://localhost:5000
```

### Step 3: Open Frontend
Open `c:\Users\Shanmuga priya\OneDrive\Desktop\stock\frontend\index.html` in your browser

---

## How to Use

1. **Login**: Enter any username → Click "Start Analyzing Stocks"

2. **Analyze a Stock**:
   - Indian stocks: RELIANCE.NS, TCS.NS, INFY.NS
   - US stocks: AAPL, MSFT, GOOGL
   - Wait 5-10 seconds for results

3. **View Results**:
   - 1-year price chart
   - AI prediction (Buy/Sell/Hold)
   - Price forecast

4. **View History**: Click "History" to see past analyses

---

## ⚠️ Educational Disclaimer

**This app is for learning purposes only. Not for real investment decisions!**

All predictions are based on simple machine learning models and should not be used for actual trading.

---

## 📞 Troubleshooting

**Backend won't start?**
```bash
pip install Flask Flask-CORS yfinance pandas numpy scikit-learn
```

**"No data found for symbol"?**
- For Indian stocks, use `.NS` suffix (e.g., RELIANCE.NS)
- Check spelling of symbol

**CORS errors?**
- Make sure backend is running on localhost:5000
- Refresh the page

---

## ✅ Ready for College Demo!

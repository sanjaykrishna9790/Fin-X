"""
AI Stock Analysis Backend - Flask Application
Educational stock analysis with ML-based price prediction
"""

from flask import Flask, request, jsonify, session
from flask_cors import CORS
from datetime import datetime
import os
import sys

# Add modules directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))

from data_fetcher import fetch_stock_data, validate_symbol
from ml_model import train_and_predict
from signal_generator import generate_signal
from history_manager import save_analysis, get_recent_history


app = Flask(__name__)
app.secret_key = 'stock-analysis-secret-key-2026'  # For session management
CORS(app)  # Enable CORS for frontend


@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'message': 'AI Stock Analysis Backend is running',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/login', methods=['POST'])
def login():
    """
    Simple username-only login
    Stores username in session
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        
        if not username:
            return jsonify({
                'success': False,
                'message': 'Please enter a username'
            }), 400
        
        # Store in session
        session['username'] = username
        session['logged_in'] = True
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'username': username
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Login error: {str(e)}'
        }), 500


@app.route('/api/analyze', methods=['POST'])
def analyze_stock():
    """
    Analyze a stock symbol
    
    Request body:
        {
            "symbol": "AAPL" or "RELIANCE.NS"
        }
    
    Returns:
        Stock data, price chart, ML prediction, and Buy/Sell/Hold signal
    """
    try:
        data = request.get_json()
        symbol = data.get('symbol', '').strip().upper()
        
        if not symbol:
            return jsonify({
                'success': False,
                'message': 'Please enter a stock symbol'
            }), 400
        
        # Validate symbol format
        if not validate_symbol(symbol):
            return jsonify({
                'success': False,
                'message': 'Invalid stock symbol format. Use letters, numbers, and dots only.'
            }), 400
        
        print(f"\n[ANALYZING] Stock: {symbol}")
        
        # Step 1: Fetch stock data from Yahoo Finance
        print("  -> Fetching data from Yahoo Finance...")
        stock_data = fetch_stock_data(symbol)
        print(f"  [OK] Got {stock_data['data_points']} days of data")
        
        # Step 2: Train ML model and predict next-day price
        print("  -> Training ML model...")
        prediction = train_and_predict(stock_data['prices'])
        print(f"  [OK] Predicted price: {prediction['predicted_price']} ({prediction['percent_change']:+.2f}%)")
        
        # Step 3: Generate Buy/Sell/Hold signal
        print("  -> Generating trading signal...")
        signal = generate_signal(prediction)
        print(f"  [OK] Signal: {signal['signal']}")
        
        # Step 4: Save to history
        print("  -> Saving to history...")
        save_analysis(
            stock_data['symbol'],
            stock_data['company_name'],
            prediction,
            signal
        )
        print("  [OK] Saved to history")
        
        # Return complete analysis
        return jsonify({
            'success': True,
            'data': {
                'stock': stock_data,
                'prediction': prediction,
                'signal': signal
            }
        })
        
    except Exception as e:
        error_message = str(e)
        print(f"  [ERROR] {error_message}")
        
        return jsonify({
            'success': False,
            'message': error_message
        }), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """
    Get analysis history
    
    Returns:
        List of recent stock analyses
    """
    try:
        history = get_recent_history(limit=50)
        
        return jsonify({
            'success': True,
            'count': len(history),
            'data': history
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Failed to load history: {str(e)}'
        }), 500


if __name__ == '__main__':
    print("\n" + "="*60)
    print("*** AI STOCK ANALYSIS BACKEND ***")
    print("="*60)
    print("\n[Educational Stock Analysis with ML Prediction]")
    print("WARNING: For educational purposes only, not financial advice\n")
    print("Server starting on: http://localhost:5000")
    print("API Endpoints:")
    print("   POST /api/login     - User login")
    print("   POST /api/analyze   - Analyze stock")
    print("   GET  /api/history   - Get history")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

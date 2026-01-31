"""
ML Model Module
Linear Regression model for stock price prediction
"""

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler


def prepare_features(prices):
    """
    Prepare features from price data for ML model
    
    Args:
        prices (list): List of price dictionaries with 'close' values
    
    Returns:
        tuple: (X features, y targets, scaler)
    """
    # Extract closing prices
    closing_prices = [p['close'] for p in prices]
    
    # Create features: use last N days to predict next day
    window_size = 5  # Use last 5 days to predict next day
    
    X = []  # Features
    y = []  # Targets
    
    for i in range(len(closing_prices) - window_size):
        # Features: last 5 days of prices
        window = closing_prices[i:i + window_size]
        
        # Additional features
        avg_price = np.mean(window)
        price_trend = window[-1] - window[0]  # Overall trend
        volatility = np.std(window)  # Price volatility
        
        X.append([
            *window,  # Last 5 prices
            avg_price,
            price_trend,
            volatility
        ])
        
        # Target: next day's price
        y.append(closing_prices[i + window_size])
    
    return np.array(X), np.array(y)


def train_and_predict(prices):
    """
    Train Linear Regression model and predict next day's price
    
    Args:
        prices (list): List of price dictionaries
    
    Returns:
        dict: Prediction results with predicted price and confidence
    """
    try:
        if len(prices) < 30:
            raise Exception("Insufficient data for prediction. Need at least 30 days of price data.")
        
        # Prepare features
        X, y = prepare_features(prices)
        
        if len(X) < 10:
            raise Exception("Not enough data points for reliable prediction.")
        
        # Scale features for better model performance
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # Train Linear Regression model
        model = LinearRegression()
        model.fit(X_scaled, y)
        
        # Calculate model score (R² score)
        train_score = model.score(X_scaled, y)
        
        # Prepare last window for prediction
        closing_prices = [p['close'] for p in prices]
        last_window = closing_prices[-5:]
        
        avg_price = np.mean(last_window)
        price_trend = last_window[-1] - last_window[0]
        volatility = np.std(last_window)
        
        last_features = np.array([[
            *last_window,
            avg_price,
            price_trend,
            volatility
        ]])
        
        # Scale features
        last_features_scaled = scaler.transform(last_features)
        
        # Predict next day's price
        predicted_price = model.predict(last_features_scaled)[0]
        
        # Current price
        current_price = closing_prices[-1]
        
        # Calculate confidence (based on R² score)
        # R² ranges from 0 to 1, convert to percentage
        confidence = min(max(train_score * 100, 0), 100)
        
        # Ensure prediction is reasonable (within 20% of current price)
        max_change = current_price * 0.2
        if abs(predicted_price - current_price) > max_change:
            # Cap the prediction
            if predicted_price > current_price:
                predicted_price = current_price + max_change
            else:
                predicted_price = current_price - max_change
        
        return {
            'current_price': round(current_price, 2),
            'predicted_price': round(predicted_price, 2),
            'price_change': round(predicted_price - current_price, 2),
            'percent_change': round(((predicted_price - current_price) / current_price) * 100, 2),
            'confidence': round(confidence, 1),
            'model_score': round(train_score, 3)
        }
        
    except Exception as e:
        raise Exception(f"Prediction error: {str(e)}")

"""
Data Fetcher Module
Fetches 1-year stock price data from Yahoo Finance
Falls back to demo data if API fails (for college presentations)
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def fetch_stock_data(symbol):
    """
    Fetch 1-year historical stock data from Yahoo Finance
    Falls back to demo data if API fails
    
    Args:
        symbol (str): Stock symbol (e.g., 'AAPL', 'RELIANCE.NS')
    
    Returns:
        dict: Stock data with symbol, prices, and metadata
        
    Raises:
        Exception: If symbol is invalid or data cannot be fetched
    """
    try:
        # Try Yahoo Finance first
        ticker = yf.Ticker(symbol)
        
        # Get 1 year of historical data
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)
        
        # Fetch data with timeout
        hist = ticker.history(start=start_date, end=end_date)
        
        if hist.empty:
            # API returned no data - use demo data
            print(f"  [INFO] No data from Yahoo Finance, using demo data for {symbol}")
            return get_demo_data(symbol)
        
        # Reset index to make date a column
        hist.reset_index(inplace=True)
        
        # Prepare data for response
        prices = []
        for _, row in hist.iterrows():
            prices.append({
                'date': row['Date'].strftime('%Y-%m-%d'),
                'open': round(float(row['Open']), 2),
                'high': round(float(row['High']), 2),
                'low': round(float(row['Low']), 2),
                'close': round(float(row['Close']), 2),
                'volume': int(row['Volume'])
            })
        
        # Get basic info
        info = ticker.info
        company_name = info.get('longName', symbol)
        
        return {
            'symbol': symbol.upper(),
            'company_name': company_name,
            'prices': prices,
            'data_points': len(prices),
            'fetched_at': datetime.now().isoformat()
        }
        
    except Exception as e:
        # Any error - fall back to demo data
        print(f"  [INFO] Yahoo Finance error, using demo data for {symbol}")
        return get_demo_data(symbol)


def get_demo_data(symbol):
    """
    Get demo/sample data for demonstration purposes
    
    Args:
        symbol (str): Stock symbol
    
    Returns:
        dict: Demo stock data
    """
    from demo_data import generate_demo_stock_data
    return generate_demo_stock_data(symbol)


def validate_symbol(symbol):
    """
    Check if a stock symbol format is valid
    
    Args:
        symbol (str): Stock symbol to validate
    
    Returns:
        bool: True if valid format
    """
    if not symbol or len(symbol) < 1:
        return False
    
    # Basic validation - alphanumeric and dots only
    allowed_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.')
    return all(c in allowed_chars for c in symbol.upper())

"""
Demo Data Module
Provides sample stock data for demonstration purposes
"""

from datetime import datetime, timedelta
import random


def generate_demo_stock_data(symbol):
    """
    Generate realistic demo stock data for college presentation
    
    Args:
        symbol (str): Stock symbol (used for naming)
    
    Returns:
        dict: Formatted stock data matching real API structure
    """
    # Company names for demo
    demo_companies = {
        'DEMO': 'Demo Tech Corporation',
        'RELIANCE.NS': 'Reliance Industries Limited',
        'TCS.NS': 'Tata Consultancy Services',
        'TCS': 'Tata Consultancy Services',
        'INFY.NS': 'Infosys Limited',
        'AAPL': 'Apple Inc.',
        'MSFT': 'Microsoft Corporation',
        'GOOGL': 'Alphabet Inc.',
        'TSLA': 'Tesla Inc.'
    }
    
    company_name = demo_companies.get(symbol.upper(), f'{symbol} Demo Company')
    
    # Generate 252 days of data (1 year of trading days)
    end_date = datetime.now()
    prices = []
    
    # Starting price (varies by symbol)
    if 'RELIANCE' in symbol.upper():
        base_price = 2400
    elif 'TCS' in symbol.upper():
        base_price = 3500
    elif 'INFY' in symbol.upper():
        base_price = 1450
    elif 'AAPL' in symbol.upper():
        base_price = 175
    elif 'MSFT' in symbol.upper():
        base_price = 380
    elif 'GOOGL' in symbol.upper():
        base_price = 140
    elif 'TSLA' in symbol.upper():
        base_price = 245
    else:
        base_price = 100
    
    current_price = base_price
    
    # Generate realistic price movement
    for i in range(252, 0, -1):
        date = end_date - timedelta(days=i)
        
        # Skip weekends
        if date.weekday() >= 5:
            continue
        
        # Random daily movement (-3% to +3%)
        daily_change = random.uniform(-0.03, 0.03)
        current_price = current_price * (1 + daily_change)
        
        # Add some volatility
        daily_volatility = random.uniform(0.005, 0.015)
        
        open_price = current_price * (1 + random.uniform(-0.01, 0.01))
        high_price = max(open_price, current_price) * (1 + daily_volatility)
        low_price = min(open_price, current_price) * (1 - daily_volatility)
        close_price = current_price
        volume = random.randint(1000000, 10000000)
        
        prices.append({
            'date': date.strftime('%Y-%m-%d'),
            'open': round(open_price, 2),
            'high': round(high_price, 2),
            'low': round(low_price, 2),
            'close': round(close_price, 2),
            'volume': volume
        })
    
    return {
        'symbol': symbol.upper(),
        'company_name': company_name,
        'prices': prices,
        'data_points': len(prices),
        'fetched_at': datetime.now().isoformat()
    }

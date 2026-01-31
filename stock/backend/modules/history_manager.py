"""
History Manager Module
Manages analysis history in JSON file
"""

import json
import os
from datetime import datetime


HISTORY_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'history.json')


def load_history():
    """
    Load analysis history from JSON file
    
    Returns:
        list: List of historical analyses
    """
    try:
        if not os.path.exists(HISTORY_FILE):
            return []
        
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading history: {e}")
        return []


def save_analysis(symbol, company_name, prediction, signal):
    """
    Save analysis to history
    
    Args:
        symbol (str): Stock symbol
        company_name (str): Company name
        prediction (dict): Prediction data
        signal (dict): Signal data
    """
    try:
        # Load existing history
        history = load_history()
        
        # Create new entry
        entry = {
            'symbol': symbol,
            'company_name': company_name,
            'current_price': prediction['current_price'],
            'predicted_price': prediction['predicted_price'],
            'percent_change': prediction['percent_change'],
            'signal': signal['signal'],
            'target_price': signal['target_price'],
            'stop_loss': signal['stop_loss'],
            'risk_level': signal['risk_level'],
            'confidence': prediction['confidence'],
            'analyzed_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'timestamp': datetime.now().isoformat()
        }
        
        # Add to beginning of list
        history.insert(0, entry)
        
        # Keep only last 100 entries
        history = history[:100]
        
        # Save to file
        os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, indent=2)
        
        return entry
        
    except Exception as e:
        print(f"Error saving to history: {e}")
        return None


def get_recent_history(limit=50):
    """
    Get recent analysis history
    
    Args:
        limit (int): Maximum number of entries to return
    
    Returns:
        list: Recent analyses
    """
    history = load_history()
    return history[:limit]

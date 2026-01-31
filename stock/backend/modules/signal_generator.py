"""
Signal Generator Module
Generates Buy/Sell/Hold signals based on ML predictions
"""


def generate_signal(prediction_data):
    """
    Generate Buy/Sell/Hold signal with explanation
    
    Args:
        prediction_data (dict): Prediction results from ML model
    
    Returns:
        dict: Signal with recommendation and explanation
    """
    percent_change = prediction_data['percent_change']
    confidence = prediction_data['confidence']
    current_price = prediction_data['current_price']
    predicted_price = prediction_data['predicted_price']
    
    # Signal thresholds
    BUY_THRESHOLD = 2.0  # 2% increase
    SELL_THRESHOLD = -2.0  # 2% decrease
    
    # Determine signal and trading levels
    if percent_change > BUY_THRESHOLD:
        signal = 'BUY'
        badge_color = 'success'
        target_price = round(max(predicted_price, current_price * 1.03), 2)
        stop_loss = round(current_price * 0.985, 2)
        risk_level = "Low-Medium"
        explanation = generate_buy_explanation(percent_change, current_price, predicted_price)
    elif percent_change < SELL_THRESHOLD:
        signal = 'SELL'
        badge_color = 'danger'
        target_price = round(min(predicted_price, current_price * 0.97), 2)
        stop_loss = round(current_price * 1.015, 2)
        risk_level = "Medium"
        explanation = generate_sell_explanation(percent_change, current_price, predicted_price)
    else:
        signal = 'HOLD'
        badge_color = 'warning'
        target_price = current_price
        stop_loss = current_price
        risk_level = "Very Low"
        explanation = generate_hold_explanation(percent_change, current_price, predicted_price)
    
    return {
        'signal': signal,
        'badge_color': badge_color,
        'explanation': explanation,
        'percent_change': percent_change,
        'confidence': confidence,
        'target_price': target_price,
        'stop_loss': stop_loss,
        'risk_level': risk_level
    }


def generate_buy_explanation(percent_change, current_price, predicted_price):
    """Generate beginner-friendly BUY explanation"""
    return (
        f"Our analysis suggests the stock price may increase by {abs(percent_change):.1f}% "
        f"(from ₹{current_price} to ₹{predicted_price}). "
        f"This could be a good time to consider buying, as the trend looks positive. "
        f"Remember, this is just a prediction based on recent data patterns."
    )


def generate_sell_explanation(percent_change, current_price, predicted_price):
    """Generate beginner-friendly SELL explanation"""
    return (
        f"Our analysis suggests the stock price may decrease by {abs(percent_change):.1f}% "
        f"(from ₹{current_price} to ₹{predicted_price}). "
        f"If you own this stock, you might want to consider selling to avoid potential losses. "
        f"However, this is just a prediction based on recent trends."
    )


def generate_hold_explanation(percent_change, current_price, predicted_price):
    """Generate beginner-friendly HOLD explanation"""
    if percent_change > 0:
        direction = "slight increase"
    elif percent_change < 0:
        direction = "slight decrease"
    else:
        direction = "stable"
    
    return (
        f"Our analysis shows a {direction} of {abs(percent_change):.1f}% "
        f"(from ₹{current_price} to around ₹{predicted_price}). "
        f"The predicted change is small, so it may be best to hold your position for now. "
        f"Wait and watch for clearer signals before making any moves."
    )

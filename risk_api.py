"""
Real-Time Risk Scoring API
REST API for cart abandonment risk assessment.
"""

import pickle
from typing import Dict, List

import numpy as np
from flask import Flask, request, jsonify


app = Flask(__name__)

# Global model storage
MODEL_DATA = None


def load_model(model_path: str = "abandonment_model.pkl"):
    """Load the trained model"""
    global MODEL_DATA
    with open(model_path, 'rb') as f:
        MODEL_DATA = pickle.load(f)
    print("Model loaded successfully")


def extract_features(session_data: Dict) -> np.ndarray:
    """Extract features from session data"""
    cart_value = session_data.get('cart_value', 0)
    cart_items = session_data.get('cart_items', 0)
    session_duration = session_data.get('session_duration', 0)
    browse_count = session_data.get('browse_count', 0)
    add_to_cart_count = session_data.get('add_to_cart_count', 0)
    view_cart_count = session_data.get('view_cart_count', 0)
    avg_time_between_events = session_data.get('avg_time_between_events', 0)
    delivery_fee = session_data.get('delivery_fee', 0)
    has_delivery_fee = 1 if delivery_fee > 0 else 0
    
    return np.array([[
        cart_value,
        cart_items,
        session_duration,
        browse_count,
        add_to_cart_count,
        view_cart_count,
        avg_time_between_events,
        has_delivery_fee,
        delivery_fee
    ]])


def predict_abandonment_reason(features: np.ndarray, risk_score: float) -> str:
    """Predict the most likely abandonment reason based on features"""
    cart_value = features[0][0]
    delivery_fee = features[0][8]
    session_duration = features[0][2]
    
    # Rule-based reason prediction
    if delivery_fee > 10:
        return "high_delivery_fee"
    elif cart_value > 200:
        return "price_sensitivity"
    elif delivery_fee > 0 and cart_value + delivery_fee > cart_value * 1.15:
        return "unexpected_costs"
    elif session_duration < 60:
        return "distraction"
    elif session_duration > 300:
        return "comparison_shopping"
    elif risk_score > 80:
        return "payment_friction"
    else:
        return "technical_issue"


@app.route('/api/risk-assessment', methods=['POST'])
def risk_assessment():
    """
    Assess cart abandonment risk for a session
    
    Expected JSON payload:
    {
        "session_id": "string",
        "cart_value": float,
        "cart_items": int,
        "session_duration": float (seconds),
        "browse_count": int,
        "add_to_cart_count": int,
        "view_cart_count": int,
        "avg_time_between_events": float (seconds),
        "delivery_fee": float (optional)
    }
    
    Returns:
    {
        "session_id": "string",
        "risk_score": int (0-100),
        "risk_level": "low" | "medium" | "high",
        "predicted_reason": "string",
        "confidence": float
    }
    """
    if MODEL_DATA is None:
        return jsonify({"error": "Model not loaded"}), 500
    
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        session_id = data.get('session_id', 'unknown')
        
        # Extract features
        features = extract_features(data)
        
        # Get model prediction
        model = MODEL_DATA['model']
        
        # Predict probability of abandonment
        proba = model.predict_proba(features)[0]
        abandonment_probability = proba[1]  # Probability of class 1 (abandoned)
        
        # Convert to risk score (0-100)
        risk_score = int(abandonment_probability * 100)
        
        # Determine risk level
        if risk_score < 30:
            risk_level = "low"
        elif risk_score < 70:
            risk_level = "medium"
        else:
            risk_level = "high"
        
        # Predict abandonment reason
        predicted_reason = predict_abandonment_reason(features, risk_score)
        
        response = {
            "session_id": session_id,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "predicted_reason": predicted_reason,
            "confidence": round(float(abandonment_probability), 4)
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": MODEL_DATA is not None
    }), 200


@app.route('/api/batch-assessment', methods=['POST'])
def batch_assessment():
    """
    Assess risk for multiple sessions
    
    Expected JSON payload:
    {
        "sessions": [
            {session_data},
            {session_data},
            ...
        ]
    }
    """
    if MODEL_DATA is None:
        return jsonify({"error": "Model not loaded"}), 500
    
    try:
        data = request.get_json()
        sessions = data.get('sessions', [])
        
        if not sessions:
            return jsonify({"error": "No sessions provided"}), 400
        
        results = []
        for session_data in sessions:
            features = extract_features(session_data)
            model = MODEL_DATA['model']
            proba = model.predict_proba(features)[0]
            abandonment_probability = proba[1]
            risk_score = int(abandonment_probability * 100)
            
            if risk_score < 30:
                risk_level = "low"
            elif risk_score < 70:
                risk_level = "medium"
            else:
                risk_level = "high"
            
            predicted_reason = predict_abandonment_reason(features, risk_score)
            
            results.append({
                "session_id": session_data.get('session_id', 'unknown'),
                "risk_score": risk_score,
                "risk_level": risk_level,
                "predicted_reason": predicted_reason,
                "confidence": round(float(abandonment_probability), 4)
            })
        
        return jsonify({"results": results}), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def main():
    """Start the API server"""
    print("Loading model...")
    load_model()
    print("Starting API server...")
    app.run(host='0.0.0.0', port=5001, debug=True)


if __name__ == "__main__":
    main()

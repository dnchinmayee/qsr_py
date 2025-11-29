"""
Example integration showing how to use the Risk Assessment API
in a real application scenario.
"""

import requests
from datetime import datetime, timedelta


class RiskAssessmentClient:
    """Client for interacting with the Risk Assessment API"""
    
    def __init__(self, base_url: str = "http://localhost:5001"):
        self.base_url = base_url
    
    def assess_risk(self, session_data: dict) -> dict:
        """Assess risk for a single session"""
        url = f"{self.base_url}/api/risk-assessment"
        response = requests.post(url, json=session_data)
        response.raise_for_status()
        return response.json()
    
    def assess_batch(self, sessions: list) -> dict:
        """Assess risk for multiple sessions"""
        url = f"{self.base_url}/api/batch-assessment"
        response = requests.post(url, json={"sessions": sessions})
        response.raise_for_status()
        return response.json()
    
    def health_check(self) -> dict:
        """Check API health"""
        url = f"{self.base_url}/api/health"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()


class CartSession:
    """Simulates a real-time cart session"""
    
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.cart_value = 0.0
        self.cart_items = 0
        self.browse_count = 0
        self.add_to_cart_count = 0
        self.view_cart_count = 0
        self.events = []
        self.start_time = datetime.now()
        self.delivery_fee = 0.0
    
    def browse_product(self):
        """User browses a product"""
        self.browse_count += 1
        self.events.append({
            "type": "browse",
            "timestamp": datetime.now().isoformat()
        })
    
    def add_to_cart(self, price: float):
        """User adds item to cart"""
        self.cart_value += price
        self.cart_items += 1
        self.add_to_cart_count += 1
        self.events.append({
            "type": "add_to_cart",
            "price": price,
            "timestamp": datetime.now().isoformat()
        })
    
    def view_cart(self):
        """User views cart"""
        self.view_cart_count += 1
        self.events.append({
            "type": "view_cart",
            "timestamp": datetime.now().isoformat()
        })
    
    def set_delivery_fee(self, fee: float):
        """Set delivery fee"""
        self.delivery_fee = fee
    
    def get_session_data(self) -> dict:
        """Get current session data for risk assessment"""
        session_duration = (datetime.now() - self.start_time).total_seconds()
        
        if len(self.events) > 1:
            avg_time = session_duration / len(self.events)
        else:
            avg_time = 0
        
        return {
            "session_id": self.session_id,
            "cart_value": self.cart_value,
            "cart_items": self.cart_items,
            "session_duration": session_duration,
            "browse_count": self.browse_count,
            "add_to_cart_count": self.add_to_cart_count,
            "view_cart_count": self.view_cart_count,
            "avg_time_between_events": avg_time,
            "delivery_fee": self.delivery_fee
        }


def example_real_time_monitoring():
    """Example: Real-time risk monitoring during checkout"""
    print("=== Real-Time Risk Monitoring Example ===\n")
    
    client = RiskAssessmentClient()
    
    # Check API health
    health = client.health_check()
    print(f"API Status: {health['status']}")
    print(f"Model Loaded: {health['model_loaded']}\n")
    
    # Simulate a user session
    session = CartSession("session_realtime_001")
    
    # User browses products
    print("User browsing products...")
    for _ in range(5):
        session.browse_product()
    
    # User adds items to cart
    print("User adding items to cart...")
    session.add_to_cart(79.99)  # Headphones
    session.add_to_cart(129.99)  # Coffee maker
    session.add_to_cart(49.99)  # Laptop stand
    
    # User views cart
    print("User viewing cart...")
    session.view_cart()
    
    # Calculate delivery fee
    session.set_delivery_fee(12.99)
    
    # Assess risk before checkout
    print("\nAssessing abandonment risk...")
    session_data = session.get_session_data()
    result = client.assess_risk(session_data)
    
    print(f"\nRisk Assessment Results:")
    print(f"  Session ID: {result['session_id']}")
    print(f"  Risk Score: {result['risk_score']}/100")
    print(f"  Risk Level: {result['risk_level'].upper()}")
    print(f"  Predicted Reason: {result['predicted_reason']}")
    print(f"  Confidence: {result['confidence']:.2%}")
    
    # Take action based on risk level
    if result['risk_level'] == 'high':
        print("\n⚠️  HIGH RISK DETECTED!")
        print("Recommended Actions:")
        if result['predicted_reason'] == 'high_delivery_fee':
            print("  - Offer free shipping promotion")
            print("  - Show delivery fee discount code")
        elif result['predicted_reason'] == 'price_sensitivity':
            print("  - Apply 10% discount code")
            print("  - Show payment plan options")
        elif result['predicted_reason'] == 'payment_friction':
            print("  - Simplify checkout process")
            print("  - Offer guest checkout")
    elif result['risk_level'] == 'medium':
        print("\n⚡ MEDIUM RISK - Monitor closely")
        print("  - Show trust badges")
        print("  - Display customer reviews")
    else:
        print("\n✓ LOW RISK - Proceed normally")


def example_batch_analysis():
    """Example: Batch analysis of multiple sessions"""
    print("\n\n=== Batch Analysis Example ===\n")
    
    client = RiskAssessmentClient()
    
    # Simulate multiple sessions
    sessions = [
        {
            "session_id": "batch_session_001",
            "cart_value": 299.99,
            "cart_items": 4,
            "session_duration": 240,
            "browse_count": 10,
            "add_to_cart_count": 4,
            "view_cart_count": 2,
            "avg_time_between_events": 20.0,
            "delivery_fee": 15.99
        },
        {
            "session_id": "batch_session_002",
            "cart_value": 59.99,
            "cart_items": 1,
            "session_duration": 90,
            "browse_count": 3,
            "add_to_cart_count": 1,
            "view_cart_count": 1,
            "avg_time_between_events": 15.0,
            "delivery_fee": 5.99
        },
        {
            "session_id": "batch_session_003",
            "cart_value": 450.00,
            "cart_items": 5,
            "session_duration": 420,
            "browse_count": 15,
            "add_to_cart_count": 5,
            "view_cart_count": 3,
            "avg_time_between_events": 28.0,
            "delivery_fee": 0.0
        }
    ]
    
    print(f"Analyzing {len(sessions)} sessions...")
    results = client.assess_batch(sessions)
    
    print("\nBatch Analysis Results:")
    print("-" * 80)
    
    high_risk_count = 0
    for result in results['results']:
        print(f"\nSession: {result['session_id']}")
        print(f"  Risk Score: {result['risk_score']}/100 ({result['risk_level'].upper()})")
        print(f"  Predicted Reason: {result['predicted_reason']}")
        
        if result['risk_level'] == 'high':
            high_risk_count += 1
    
    print("\n" + "-" * 80)
    print(f"Summary: {high_risk_count}/{len(sessions)} sessions at high risk")
    print(f"Intervention Rate: {(high_risk_count/len(sessions))*100:.1f}%")


if __name__ == "__main__":
    try:
        example_real_time_monitoring()
        example_batch_analysis()
        
        print("\n" + "="*80)
        print("Integration examples completed successfully!")
        print("="*80)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to API")
        print("Make sure the API server is running:")
        print("  python risk_api.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")

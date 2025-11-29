"""
Model Training Module for Cart Abandonment Risk Prediction
Trains a gradient boosting model on synthetic event data.
"""

import json
import pickle
from collections import defaultdict
from typing import Dict, List, Tuple

import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


class AbandonmentModelTrainer:
    """Trains and saves abandonment prediction model"""
    
    def __init__(self):
        self.model = None
        self.reason_encoder = LabelEncoder()
        self.feature_names = [
            'cart_value',
            'cart_items',
            'session_duration',
            'browse_count',
            'add_to_cart_count',
            'view_cart_count',
            'avg_time_between_events',
            'has_delivery_fee',
            'delivery_fee_amount'
        ]
    
    def load_events(self, filepath: str = "cart_events.json") -> List[Dict]:
        """Load events from JSON file"""
        with open(filepath, 'r') as f:
            return json.load(f)
    
    def extract_session_features(self, events: List[Dict]) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Extract features from events grouped by session"""
        sessions = defaultdict(list)
        
        # Group events by session
        for event in events:
            sessions[event['session_id']].append(event)
        
        features = []
        labels = []
        reasons = []
        
        for session_id, session_events in sessions.items():
            # Sort by timestamp
            session_events.sort(key=lambda x: x['timestamp'])
            
            # Extract features
            cart_value = 0
            cart_items = 0
            browse_count = 0
            add_to_cart_count = 0
            view_cart_count = 0
            delivery_fee = 0
            has_delivery_fee = 0
            abandoned = False
            abandonment_reason = None
            
            for event in session_events:
                if event['event_type'] == 'browse':
                    browse_count += 1
                elif event['event_type'] == 'add_to_cart':
                    add_to_cart_count += 1
                elif event['event_type'] == 'view_cart':
                    view_cart_count += 1
                elif event['event_type'] == 'cart_abandon':
                    abandoned = True
                    cart_value = event['cart_value']
                    cart_items = event['cart_items']
                    if event.get('metadata'):
                        abandonment_reason = event['metadata'].get('reason', 'unknown')
                        delivery_fee = event['metadata'].get('delivery_fee', 0)
                        has_delivery_fee = 1 if delivery_fee > 0 else 0
                elif event['event_type'] == 'checkout_complete':
                    cart_value = event['cart_value']
                    cart_items = event['cart_items']
            
            # Calculate session duration and avg time between events
            if len(session_events) > 1:
                from datetime import datetime
                start_time = datetime.fromisoformat(session_events[0]['timestamp'])
                end_time = datetime.fromisoformat(session_events[-1]['timestamp'])
                session_duration = (end_time - start_time).total_seconds()
                avg_time_between_events = session_duration / (len(session_events) - 1)
            else:
                session_duration = 0
                avg_time_between_events = 0
            
            feature_vector = [
                cart_value,
                cart_items,
                session_duration,
                browse_count,
                add_to_cart_count,
                view_cart_count,
                avg_time_between_events,
                has_delivery_fee,
                delivery_fee
            ]
            
            features.append(feature_vector)
            labels.append(1 if abandoned else 0)
            reasons.append(abandonment_reason if abandoned else 'completed')
        
        return np.array(features), np.array(labels), np.array(reasons)
    
    def train(self, events_file: str = "cart_events.json"):
        """Train the model on event data"""
        print("Loading events...")
        events = self.load_events(events_file)
        print(f"Loaded {len(events)} events")
        
        print("Extracting features...")
        X, y, reasons = self.extract_session_features(events)
        print(f"Extracted features for {len(X)} sessions")
        print(f"Abandonment rate: {y.mean():.2%}")
        
        # Encode reasons
        self.reason_encoder.fit(reasons)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        print("Training model...")
        self.model = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=5,
            random_state=42
        )
        self.model.fit(X_train, y_train)
        
        # Evaluate
        train_score = self.model.score(X_train, y_train)
        test_score = self.model.score(X_test, y_test)
        
        print(f"Training accuracy: {train_score:.4f}")
        print(f"Test accuracy: {test_score:.4f}")
        
        # Feature importance
        print("\nFeature Importance:")
        for name, importance in zip(self.feature_names, self.model.feature_importances_):
            print(f"  {name}: {importance:.4f}")
        
        return self.model
    
    def save_model(self, model_path: str = "abandonment_model.pkl"):
        """Save trained model and encoder"""
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        model_data = {
            'model': self.model,
            'reason_encoder': self.reason_encoder,
            'feature_names': self.feature_names
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"Model saved to {model_path}")
    
    @staticmethod
    def load_model(model_path: str = "abandonment_model.pkl") -> Dict:
        """Load trained model and encoder"""
        with open(model_path, 'rb') as f:
            return pickle.load(f)


def main():
    """Train and save the model"""
    trainer = AbandonmentModelTrainer()
    trainer.train()
    trainer.save_model()
    print("\nModel training complete!")


if __name__ == "__main__":
    main()

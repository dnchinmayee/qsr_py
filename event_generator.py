"""
Simulated Event Generation Service for Cart Abandonment Scenarios
Generates realistic user behavior patterns and abandonment events.
"""

import json
import random
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from enum import Enum
from typing import List
from uuid import uuid4


class EventType(Enum):
    """Types of events in the user journey"""
    BROWSE = "browse"
    ADD_TO_CART = "add_to_cart"
    REMOVE_FROM_CART = "remove_from_cart"
    VIEW_CART = "view_cart"
    CHECKOUT_START = "checkout_start"
    CHECKOUT_COMPLETE = "checkout_complete"
    CART_ABANDON = "cart_abandon"


class AbandonmentReason(Enum):
    """Reasons for cart abandonment"""
    PRICE_SENSITIVITY = "price_sensitivity"
    HIGH_DELIVERY_FEE = "high_delivery_fee"
    PAYMENT_FRICTION = "payment_friction"
    UNEXPECTED_COSTS = "unexpected_costs"
    COMPARISON_SHOPPING = "comparison_shopping"
    DISTRACTION = "distraction"
    TECHNICAL_ISSUE = "technical_issue"


@dataclass
class Product:
    """Product in the cart"""
    product_id: str
    name: str
    price: float
    category: str


@dataclass
class Event:
    """User event"""
    event_id: str
    session_id: str
    user_id: str
    timestamp: str
    event_type: str
    product: dict = None
    cart_value: float = 0.0
    cart_items: int = 0
    metadata: dict = None


class EventGenerator:
    """Generates realistic cart abandonment scenarios"""
    
    PRODUCT_CATALOG = [
        ("Wireless Headphones", 79.99, "Electronics"),
        ("Running Shoes", 89.99, "Footwear"),
        ("Coffee Maker", 129.99, "Appliances"),
        ("Yoga Mat", 34.99, "Fitness"),
        ("Laptop Stand", 49.99, "Office"),
        ("Water Bottle", 24.99, "Accessories"),
        ("Desk Lamp", 39.99, "Office"),
        ("Backpack", 59.99, "Accessories"),
        ("Bluetooth Speaker", 69.99, "Electronics"),
        ("Fitness Tracker", 99.99, "Electronics"),
    ]
    
    def __init__(self, base_time: datetime = None):
        self.base_time = base_time or datetime.now()
    
    def generate_product(self) -> Product:
        """Generate a random product"""
        name, price, category = random.choice(self.PRODUCT_CATALOG)
        return Product(
            product_id=f"prod_{uuid4().hex[:8]}",
            name=name,
            price=price,
            category=category
        )
    
    def generate_session(self, session_id: str, user_id: str, 
                        abandonment_reason: AbandonmentReason = None) -> List[Event]:
        """Generate a complete user session with events"""
        events = []
        current_time = self.base_time
        cart = []
        
        # Browsing phase
        browse_count = random.randint(3, 8)
        for _ in range(browse_count):
            current_time += timedelta(seconds=random.randint(5, 30))
            product = self.generate_product()
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.BROWSE.value,
                product=asdict(product),
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart)
            ))
        
        # Add to cart phase
        add_count = random.randint(1, 4)
        for _ in range(add_count):
            current_time += timedelta(seconds=random.randint(10, 45))
            product = self.generate_product()
            cart.append(product)
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.ADD_TO_CART.value,
                product=asdict(product),
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart)
            ))
        
        # View cart
        current_time += timedelta(seconds=random.randint(5, 20))
        events.append(Event(
            event_id=str(uuid4()),
            session_id=session_id,
            user_id=user_id,
            timestamp=current_time.isoformat(),
            event_type=EventType.VIEW_CART.value,
            cart_value=sum(p.price for p in cart),
            cart_items=len(cart)
        ))
        
        # Determine if checkout completes or abandons
        if abandonment_reason:
            # Checkout start
            current_time += timedelta(seconds=random.randint(10, 60))
            delivery_fee = random.uniform(5.99, 15.99)
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.CHECKOUT_START.value,
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart),
                metadata={"delivery_fee": round(delivery_fee, 2)}
            ))
            
            # Abandonment
            current_time += timedelta(seconds=random.randint(30, 180))
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.CART_ABANDON.value,
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart),
                metadata={
                    "reason": abandonment_reason.value,
                    "delivery_fee": round(delivery_fee, 2),
                    "total_with_delivery": round(sum(p.price for p in cart) + delivery_fee, 2)
                }
            ))
        else:
            # Complete checkout
            current_time += timedelta(seconds=random.randint(10, 60))
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.CHECKOUT_START.value,
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart)
            ))
            
            current_time += timedelta(seconds=random.randint(20, 90))
            events.append(Event(
                event_id=str(uuid4()),
                session_id=session_id,
                user_id=user_id,
                timestamp=current_time.isoformat(),
                event_type=EventType.CHECKOUT_COMPLETE.value,
                cart_value=sum(p.price for p in cart),
                cart_items=len(cart),
                metadata={"order_id": f"order_{uuid4().hex[:12]}"}
            ))
        
        return events
    
    def generate_bulk_events(self, count: int = 5000, 
                           abandonment_rate: float = 0.7) -> List[Event]:
        """Generate bulk events with specified abandonment rate"""
        all_events = []
        
        for i in range(count):
            session_id = f"session_{uuid4().hex[:12]}"
            user_id = f"user_{uuid4().hex[:8]}"
            
            # Determine if this session abandons
            should_abandon = random.random() < abandonment_rate
            abandonment_reason = None
            
            if should_abandon:
                abandonment_reason = random.choice(list(AbandonmentReason))
            
            # Generate session events
            session_events = self.generate_session(
                session_id=session_id,
                user_id=user_id,
                abandonment_reason=abandonment_reason
            )
            
            all_events.extend(session_events)
            
            # Advance base time for next session
            self.base_time += timedelta(minutes=random.randint(1, 30))
        
        return all_events


def main():
    """Generate and save events"""
    generator = EventGenerator()
    
    print("Generating 5000 user sessions with cart abandonment scenarios...")
    events = generator.generate_bulk_events(count=5000, abandonment_rate=0.7)
    
    print(f"Generated {len(events)} total events")
    
    # Save to JSON file
    output_file = "cart_events.json"
    with open(output_file, "w") as f:
        json.dump([asdict(event) for event in events], f, indent=2)
    
    print(f"Events saved to {output_file}")
    
    # Print statistics
    event_types = {}
    abandonment_reasons = {}
    
    for event in events:
        event_types[event.event_type] = event_types.get(event.event_type, 0) + 1
        if event.event_type == EventType.CART_ABANDON.value and event.metadata:
            reason = event.metadata.get("reason")
            if reason:
                abandonment_reasons[reason] = abandonment_reasons.get(reason, 0) + 1
    
    print("\nEvent Statistics:")
    for event_type, count in sorted(event_types.items()):
        print(f"  {event_type}: {count}")
    
    print("\nAbandonment Reasons:")
    for reason, count in sorted(abandonment_reasons.items()):
        print(f"  {reason}: {count}")


if __name__ == "__main__":
    main()

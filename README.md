# QSR MVP - Cart Abandonment Event Generator

A Python service that generates realistic cart abandonment scenarios for testing and analysis.

## Features

- Simulates complete user journeys: browsing → cart building → checkout → abandonment/completion
- Creates synthetic event streams mimicking real user patterns
- Supports multiple abandonment types:
  - Price sensitivity
  - High delivery fees
  - Payment friction
  - Unexpected costs
  - Comparison shopping
  - Distraction
  - Technical issues
- Generates high-volume data (default: 5000 sessions, ~55k events)
- Configurable abandonment rate (default: 70%)

## Usage

Run the event generator:

```bash
python event_generator.py
```

This will generate `cart_events.json` containing all simulated events.

## Event Types

- `browse` - User viewing products
- `add_to_cart` - Adding items to cart
- `remove_from_cart` - Removing items from cart
- `view_cart` - Viewing cart contents
- `checkout_start` - Beginning checkout process
- `checkout_complete` - Successful purchase
- `cart_abandon` - Cart abandonment with reason

## Output

The service generates a JSON file with detailed event data including:
- Event IDs and timestamps
- Session and user IDs
- Product details
- Cart value and item count
- Abandonment reasons and metadata

## Requirements

- Python >= 3.12

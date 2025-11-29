# QSR MVP - Cart Abandonment Risk Scoring System

A complete system for generating cart abandonment scenarios, predicting abandonment risk in real-time using machine learning, and monitoring sessions through a live dashboard.

**Quick Start**: See [QUICK_START.md](QUICK_START.md) to get the backend running in 5 minutes.

**Full Setup**: See [FULL_SETUP.md](FULL_SETUP.md) for complete backend + frontend setup.

## Features

### Event Generation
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

### Risk Scoring Engine
- Lightweight ML model using scikit-learn's Gradient Boosting
- Pre-trained on synthetic historical data
- Real-time risk scoring (0-100 scale)
- Predicts abandonment reasons
- REST API for easy integration

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

For detailed setup instructions, see [SETUP.md](SETUP.md).

## Quick Start

### 1. Generate Training Data

```bash
python event_generator.py
```

This creates `cart_events.json` with ~55k events from 5000 sessions.

### 2. Train the Model

```bash
python model_trainer.py
```

This trains the ML model and saves it as `abandonment_model.pkl`.

### 3. Start the API Server

```bash
python risk_api.py
```

The API will be available at `http://localhost:5001`.

### 4. Test the API

In a new terminal:

```bash
python test_api.py
```

## API Endpoints

### POST /api/risk-assessment

Assess abandonment risk for a single session.

**Request:**
```json
{
  "session_id": "session_123",
  "cart_value": 250.50,
  "cart_items": 3,
  "session_duration": 180,
  "browse_count": 8,
  "add_to_cart_count": 3,
  "view_cart_count": 2,
  "avg_time_between_events": 15.5,
  "delivery_fee": 12.99
}
```

**Response:**
```json
{
  "session_id": "session_123",
  "risk_score": 85,
  "risk_level": "high",
  "predicted_reason": "high_delivery_fee",
  "confidence": 0.8523
}
```

### POST /api/batch-assessment

Assess risk for multiple sessions at once.

### GET /api/health

Health check endpoint.

## Event Types

- `browse` - User viewing products
- `add_to_cart` - Adding items to cart
- `remove_from_cart` - Removing items from cart
- `view_cart` - Viewing cart contents
- `checkout_start` - Beginning checkout process
- `checkout_complete` - Successful purchase
- `cart_abandon` - Cart abandonment with reason

## Model Features

The ML model uses these features for prediction:
- Cart value
- Number of items in cart
- Session duration
- Browse count
- Add to cart count
- View cart count
- Average time between events
- Delivery fee presence and amount

## Integration Example

See `example_integration.py` for a complete example showing:
- Real-time risk monitoring during checkout
- Batch analysis of multiple sessions
- Taking action based on risk levels
- Client library usage

Run it with:
```bash
python example_integration.py
```

## Project Components

This system consists of two parts:

1. **Backend API** (this directory): Python-based ML model and REST API
2. **Frontend Dashboard** (`../qsr_mvp_ui`): React-based real-time monitoring dashboard

## Requirements

### Backend
- Python >= 3.12
- scikit-learn >= 1.3.0
- numpy >= 1.24.0
- flask >= 3.0.0
- requests >= 2.31.0

### Frontend
- Node.js >= 18
- pnpm (or npm/yarn)
- See `../qsr_mvp_ui/README.md` for details

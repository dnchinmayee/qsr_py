# Quick Start Guide

Get up and running in 5 minutes.

## Prerequisites

```bash
pip install -r requirements.txt
```

Or use Make:
```bash
make install
```

## Three Simple Steps

### 1. Generate Data & Train Model

```bash
python run_workflow.py
```

Or use Make:
```bash
make workflow
```

This will:
- Generate 5,000 cart abandonment sessions
- Train the ML model
- Save everything to disk

### 2. Start the API

```bash
python risk_api.py
```

API runs on `http://localhost:5001`

### 3. Test It

In a new terminal:

```bash
python test_api.py
```

Or try the integration example:

```bash
python example_integration.py
```

## Quick API Test

```bash
curl -X POST http://localhost:5001/api/risk-assessment \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "quick_test",
    "cart_value": 250,
    "cart_items": 3,
    "session_duration": 180,
    "browse_count": 8,
    "add_to_cart_count": 3,
    "view_cart_count": 2,
    "avg_time_between_events": 15.5,
    "delivery_fee": 12.99
  }'
```

Expected response:
```json
{
  "session_id": "quick_test",
  "risk_score": 85,
  "risk_level": "high",
  "predicted_reason": "high_delivery_fee",
  "confidence": 0.8523
}
```

## That's It!

You now have a working cart abandonment risk scoring system.

For more details, see:
- [README.md](README.md) - Full documentation
- [SETUP.md](SETUP.md) - Detailed setup instructions
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Technical overview

# Setup Guide

Complete setup instructions for the Cart Abandonment Risk Scoring System.

## Prerequisites

- Python 3.12 or higher
- pip package manager

## Step-by-Step Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- scikit-learn (ML model)
- numpy (numerical operations)
- flask (REST API)
- requests (API testing)

### 2. Generate Training Data

```bash
python event_generator.py
```

This creates `cart_events.json` with approximately:
- 5,000 user sessions
- 55,000+ events
- 70% abandonment rate
- Various abandonment scenarios

Expected output:
```
Generating 5000 user sessions with cart abandonment scenarios...
Generated 55101 total events
Events saved to cart_events.json

Event Statistics:
  add_to_cart: 12508
  browse: 27593
  cart_abandon: 3480
  checkout_complete: 1520
  checkout_start: 5000
  view_cart: 5000
```

### 3. Train the ML Model

```bash
python model_trainer.py
```

This trains a Gradient Boosting classifier and saves it as `abandonment_model.pkl`.

Expected output:
```
Loading events...
Loaded 55101 events
Extracting features...
Extracted features for 5000 sessions
Abandonment rate: 69.60%
Training model...
Training accuracy: 0.9850
Test accuracy: 0.9820

Feature Importance:
  cart_value: 0.2145
  delivery_fee_amount: 0.1823
  ...
```

### 4. Start the API Server

```bash
python risk_api.py
```

The API will start on `http://localhost:5001`.

Expected output:
```
Loading model...
Model loaded successfully
Starting API server...
 * Running on http://0.0.0.0:5001
```

### 5. Test the API

In a new terminal window:

```bash
python test_api.py
```

Or use the curl examples:

```bash
./curl_examples.sh
```

Or test manually:

```bash
curl -X POST http://localhost:5001/api/risk-assessment \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "test_001",
    "cart_value": 250.50,
    "cart_items": 3,
    "session_duration": 180,
    "browse_count": 8,
    "add_to_cart_count": 3,
    "view_cart_count": 2,
    "avg_time_between_events": 15.5,
    "delivery_fee": 12.99
  }'
```

## Quick Start (All Steps)

Run the complete workflow:

```bash
python run_workflow.py
```

Then start the API:

```bash
python risk_api.py
```

## Troubleshooting

### Module Not Found Error

If you get `ModuleNotFoundError: No module named 'sklearn'`:

```bash
pip install -r requirements.txt
```

### Port Already in Use

If port 5000 is already in use, edit `risk_api.py` and change:

```python
app.run(host='0.0.0.0', port=5000, debug=True)
```

to a different port, e.g., `port=5001`.

### Model Not Found

If you get "Model not loaded" error, make sure you've run:

```bash
python model_trainer.py
```

This creates the `abandonment_model.pkl` file.

## File Structure

```
qsr_mvp/
├── event_generator.py      # Generates synthetic cart events
├── model_trainer.py         # Trains ML model
├── risk_api.py             # REST API server
├── test_api.py             # API test script
├── run_workflow.py         # Complete workflow automation
├── curl_examples.sh        # Curl command examples
├── requirements.txt        # Python dependencies
├── cart_events.json        # Generated event data (created)
├── abandonment_model.pkl   # Trained model (created)
└── README.md              # Main documentation
```

## Next Steps

- Integrate the API into your application
- Customize abandonment reasons
- Adjust model parameters
- Add more features for better predictions
- Deploy to production environment

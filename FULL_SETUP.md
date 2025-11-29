# Complete Setup Guide - Cart Abandonment Risk Scoring System

This guide covers the complete setup for both the backend API and frontend dashboard.

## Project Structure

```
.
├── qsr_mvp/              # Python backend
│   ├── event_generator.py
│   ├── model_trainer.py
│   ├── risk_api.py
│   └── ...
└── qsr_mvp_ui/           # React frontend
    ├── src/
    ├── package.json
    └── ...
```

## Backend Setup (Python)

### 1. Navigate to Backend Directory

```bash
cd qsr_mvp
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate Training Data

```bash
python event_generator.py
```

This creates `cart_events.json` with ~55,000 events from 5,000 sessions.

### 4. Train the ML Model

```bash
python model_trainer.py
```

This trains the model and saves it as `abandonment_model.pkl`.

### 5. Start the API Server

```bash
python risk_api.py
```

The API will run on `http://localhost:5000`.

**Note**: The frontend expects the API on port 5001. To change the port, edit `risk_api.py`:

```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

## Frontend Setup (React)

### 1. Navigate to Frontend Directory

```bash
cd qsr_mvp_ui
```

### 2. Install Node Dependencies

```bash
pnpm install
```

Or with npm:

```bash
npm install
```

### 3. Start Development Server

```bash
pnpm dev
```

The dashboard will be available at `http://localhost:5173`.

## Quick Start (Both Services)

### Terminal 1 - Backend API

```bash
cd qsr_mvp
python run_workflow.py  # Generate data and train model
python risk_api.py      # Start API on port 5000 (or 5001)
```

### Terminal 2 - Frontend Dashboard

```bash
cd qsr_mvp_ui
pnpm dev                # Start dashboard on port 5173
```

### Access the Dashboard

Open your browser to `http://localhost:5173`

## Features

### Backend API

- **Event Generation**: Synthetic cart abandonment data
- **ML Model**: Gradient Boosting classifier for risk prediction
- **REST API**: Risk assessment endpoints
- **Endpoints**:
  - `POST /api/risk-assessment` - Single session assessment
  - `POST /api/batch-assessment` - Multiple sessions
  - `GET /api/health` - Health check

### Frontend Dashboard

- **Real-time Monitoring**: Live session updates every 3 seconds
- **Risk Visualization**: Color-coded risk levels (low/medium/high)
- **Key Metrics**: Abandonment rate, active sessions, recovered orders, revenue impact
- **Intervention Recommendations**: Automated suggestions based on predicted reasons
- **Responsive Design**: Works on all screen sizes
- **Dark Mode**: Built-in theme support

## Configuration

### Backend Port Configuration

Edit `qsr_mvp/risk_api.py`:

```python
app.run(host='0.0.0.0', port=5001, debug=True)  # Change port here
```

### Frontend API Proxy

Edit `qsr_mvp_ui/vite.config.ts`:

```typescript
server: {
  proxy: {
    "/api": "http://localhost:5001",  // Match backend port
  },
}
```

### Update Frequency

Edit `qsr_mvp_ui/src/hooks/useCartSessions.ts`:

```typescript
const interval = setInterval(() => {
  // Update logic
}, 3000)  // Change interval (milliseconds)
```

## Testing

### Test Backend API

```bash
cd qsr_mvp
python test_api.py
```

Or use curl:

```bash
curl -X POST http://localhost:5001/api/risk-assessment \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "test_001",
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

### Test Frontend

The dashboard uses mock data by default, so it works without the backend running.

## Production Build

### Backend

The Python API can be deployed using:
- Gunicorn
- uWSGI
- Docker

Example with Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5001 risk_api:app
```

### Frontend

Build the production bundle:

```bash
cd qsr_mvp_ui
pnpm build
```

The built files will be in `dist/` directory. Deploy to:
- Vercel
- Netlify
- AWS S3 + CloudFront
- Any static hosting service

Preview production build:

```bash
pnpm preview
```

## Troubleshooting

### Backend Issues

**Module Not Found Error**:
```bash
pip install -r requirements.txt
```

**Port Already in Use**:
Change the port in `risk_api.py` or kill the process:
```bash
lsof -ti:5001 | xargs kill -9
```

**Model Not Found**:
```bash
python model_trainer.py
```

### Frontend Issues

**Dependencies Not Installed**:
```bash
pnpm install
```

**Port 5173 in Use**:
Vite will automatically use the next available port.

**API Connection Issues**:
- Check backend is running on correct port
- Verify proxy configuration in `vite.config.ts`
- Check browser console for CORS errors

## Architecture

### Data Flow

1. **Event Generation** → Synthetic cart events
2. **Model Training** → ML model learns patterns
3. **API Server** → Serves risk predictions
4. **Dashboard** → Visualizes real-time data
5. **Interventions** → Automated recommendations

### Technology Stack

**Backend**:
- Python 3.12+
- scikit-learn (ML)
- Flask (API)
- NumPy (data processing)

**Frontend**:
- React 19
- TypeScript
- Vite
- shadcn/ui
- Tailwind CSS

## Next Steps

1. **Integrate Real Data**: Replace mock data with actual cart sessions
2. **WebSocket Support**: Add real-time push updates
3. **Authentication**: Add user login and permissions
4. **Analytics**: Historical data and trend analysis
5. **A/B Testing**: Test intervention effectiveness
6. **Notifications**: Email/SMS alerts for high-risk sessions

## Support

For issues or questions:
- Check the README files in each directory
- Review the code comments
- Test with the provided examples

## License

MIT

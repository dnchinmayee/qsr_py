#!/bin/bash
# Example curl commands for testing the Risk Assessment API

echo "=== Cart Abandonment Risk Assessment API Examples ==="
echo ""

# Health check
echo "1. Health Check:"
echo "curl http://localhost:5000/api/health"
echo ""
curl http://localhost:5000/api/health
echo -e "\n"

# High risk assessment
echo "2. High Risk Session Assessment:"
echo 'curl -X POST http://localhost:5000/api/risk-assessment \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"session_id":"high_risk_001","cart_value":250.50,"cart_items":3,"session_duration":180,"browse_count":8,"add_to_cart_count":3,"view_cart_count":2,"avg_time_between_events":15.5,"delivery_fee":12.99}'"'"
echo ""
curl -X POST http://localhost:5000/api/risk-assessment \
  -H "Content-Type: application/json" \
  -d '{"session_id":"high_risk_001","cart_value":250.50,"cart_items":3,"session_duration":180,"browse_count":8,"add_to_cart_count":3,"view_cart_count":2,"avg_time_between_events":15.5,"delivery_fee":12.99}'
echo -e "\n"

# Low risk assessment
echo "3. Low Risk Session Assessment:"
echo 'curl -X POST http://localhost:5000/api/risk-assessment \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"session_id":"low_risk_001","cart_value":45.99,"cart_items":1,"session_duration":120,"browse_count":3,"add_to_cart_count":1,"view_cart_count":1,"avg_time_between_events":20.0,"delivery_fee":5.99}'"'"
echo ""
curl -X POST http://localhost:5000/api/risk-assessment \
  -H "Content-Type: application/json" \
  -d '{"session_id":"low_risk_001","cart_value":45.99,"cart_items":1,"session_duration":120,"browse_count":3,"add_to_cart_count":1,"view_cart_count":1,"avg_time_between_events":20.0,"delivery_fee":5.99}'
echo -e "\n"

# Batch assessment
echo "4. Batch Assessment:"
echo 'curl -X POST http://localhost:5000/api/batch-assessment \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"sessions":[{"session_id":"batch_001","cart_value":150.00,"cart_items":2,"session_duration":200,"browse_count":5,"add_to_cart_count":2,"view_cart_count":1,"avg_time_between_events":25.0,"delivery_fee":8.99},{"session_id":"batch_002","cart_value":89.99,"cart_items":1,"session_duration":90,"browse_count":4,"add_to_cart_count":1,"view_cart_count":1,"avg_time_between_events":15.0,"delivery_fee":0}]}'"'"
echo ""
curl -X POST http://localhost:5000/api/batch-assessment \
  -H "Content-Type: application/json" \
  -d '{"sessions":[{"session_id":"batch_001","cart_value":150.00,"cart_items":2,"session_duration":200,"browse_count":5,"add_to_cart_count":2,"view_cart_count":1,"avg_time_between_events":25.0,"delivery_fee":8.99},{"session_id":"batch_002","cart_value":89.99,"cart_items":1,"session_duration":90,"browse_count":4,"add_to_cart_count":1,"view_cart_count":1,"avg_time_between_events":15.0,"delivery_fee":0}]}'
echo -e "\n"

echo "=== Done ==="

"""
Complete workflow script to generate data, train model, and test API
"""

import subprocess
import sys
import time
import os


def run_command(command, description):
    """Run a command and print status"""
    print(f"\n{'='*60}")
    print(f"Step: {description}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True)
    
    if result.returncode != 0:
        print(f"Error: {description} failed")
        sys.exit(1)
    
    print(f"✓ {description} completed successfully")
    return result


def main():
    """Run the complete workflow"""
    print("Cart Abandonment Risk Scoring System - Complete Workflow")
    print("="*60)
    
    # Step 1: Generate events
    if not os.path.exists("cart_events.json"):
        run_command(
            "python event_generator.py",
            "Generating synthetic cart abandonment events"
        )
    else:
        print("\n✓ cart_events.json already exists, skipping generation")
    
    # Step 2: Train model
    if not os.path.exists("abandonment_model.pkl"):
        run_command(
            "python model_trainer.py",
            "Training ML model on event data"
        )
    else:
        print("\n✓ abandonment_model.pkl already exists, skipping training")
    
    print("\n" + "="*60)
    print("Workflow Complete!")
    print("="*60)
    print("\nNext steps:")
    print("1. Start the API server: python risk_api.py")
    print("2. Test the API: python test_api.py")
    print("\nOr use curl to test:")
    print('curl -X POST http://localhost:5001/api/risk-assessment \\')
    print('  -H "Content-Type: application/json" \\')
    print('  -d \'{"session_id":"test","cart_value":250,"cart_items":3,"session_duration":180,"browse_count":8,"add_to_cart_count":3,"view_cart_count":2,"avg_time_between_events":15.5,"delivery_fee":12.99}\'')


if __name__ == "__main__":
    main()

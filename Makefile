.PHONY: install generate train api test example clean help

help:
	@echo "Cart Abandonment Risk Scoring System"
	@echo ""
	@echo "Available commands:"
	@echo "  make install    - Install dependencies"
	@echo "  make generate   - Generate synthetic event data"
	@echo "  make train      - Train the ML model"
	@echo "  make api        - Start the API server"
	@echo "  make test       - Test the API"
	@echo "  make example    - Run integration example"
	@echo "  make workflow   - Run complete workflow (generate + train)"
	@echo "  make clean      - Remove generated files"
	@echo "  make all        - Install, generate, and train"

install:
# 	pip install -r requirements.txt
	uv add -r requirements.txt

generate:
	uv run event_generator.py

train:
	uv run model_trainer.py

api:
	uv run risk_api.py

test:
	uv run test_api.py

example:
	uv run example_integration.py

workflow:
	uv run run_workflow.py

clean:
	rm -f cart_events.json abandonment_model.pkl
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

all: install workflow
	@echo ""
	@echo "Setup complete! Start the API with: make api"

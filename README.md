# Ace in the Hole - Polymarket Trading System

A Python-based automated trading system for Polymarket prediction markets. Provides secure API connections, account management, order tracking, and market data analysis.

## Features

- 🔐 **Secure API Integration** - L1/L2 authentication with Polymarket CLOB API
- 💰 **Account Management** - Real-time balance tracking and portfolio valuation  
- 📊 **Order Management** - Active order tracking and historical analysis
- 📈 **Position Tracking** - Portfolio monitoring with P&L calculation
- 🌐 **Market Data** - Market discovery, price tracking, and order book analysis
- 🖥️ **Multi-Interface** - Both CLI and Streamlit web interfaces
- 🌍 **Proxy Support** - Global connectivity through HTTP/HTTPS proxies

## Quick Start

### Installation

```bash
# Install dependencies
uv pip install -e .

# Install development dependencies (optional)
uv add --dev pytest hypothesis black mypy
```

### Configuration

```bash
# Copy and edit configuration
cp config/.env.example .env
# Edit .env with your Polymarket credentials
```

### Usage

```bash
# CLI interface
uv run python -m aceinthehole --help
uv run python -m aceinthehole config-check

# Web interface  
uv run streamlit run src/aceinthehole/web/app.py

# Alternative: using the runner script
uv run python src/aceinthehole/web/run_app.py

# Direct Python usage
python main.py
```

## Configuration

The system requires a Polymarket private key for authentication. Optional API credentials can be provided for L2 authentication.

### Environment Variables

```bash
# Required
PRIVATE_KEY=your_ethereum_private_key

# Optional API credentials
API_KEY=your_api_key
API_SECRET=your_api_secret  
API_PASSPHRASE=your_api_passphrase

# Optional proxy configuration
PROXY_ENABLED=true
PROXY_HOST=your_proxy_host
PROXY_PORT=8080
```

## Development

### Testing

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src

# Run property tests only
uv run pytest -m property
```

### Code Quality

```bash
# Format code
uv run black src/ tests/

# Type checking
uv run mypy src/

# Linting
uv run flake8 src/ tests/
```

## Architecture

The system follows a modular architecture with clear separation of concerns:

- **Client Layer** - Direct API communication with Polymarket
- **Manager Layer** - Business logic for accounts, orders, positions, and market data
- **Model Layer** - Pydantic data models and configuration
- **Interface Layer** - CLI and web interfaces
- **Utility Layer** - Logging, rate limiting, and retry mechanisms

## Requirements

- Python 3.13+
- Ethereum private key for Polymarket authentication
- Optional: Polymarket API credentials for enhanced features
- Optional: HTTP/HTTPS proxy for global access

## License

[Add your license information here]

## Contributing

[Add contributing guidelines here]
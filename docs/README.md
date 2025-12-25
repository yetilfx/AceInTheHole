# Ace in the Hole - Documentation

## Overview

Ace in the Hole is a Python-based automated trading system for Polymarket prediction markets. It provides secure API connections, account management, order tracking, and market data analysis capabilities.

## Quick Start

1. **Installation**
   ```bash
   # Clone the repository
   git clone <repository-url>
   cd aceinthehole
   
   # Install dependencies
   uv pip install -e .
   ```

2. **Configuration**
   ```bash
   # Copy configuration templates
   cp config/.env.example .env
   cp config/config.toml.example config.toml
   
   # Edit .env with your credentials
   nano .env
   ```

3. **Usage**
   ```bash
   # CLI interface
   uv run python -m aceinthehole --help
   
   # Web interface
   uv run streamlit run src/aceinthehole/web/app.py
   
   # Alternative: using the runner script  
   uv run python src/aceinthehole/web/run_app.py
   
   # Direct Python usage
   python main.py
   ```

## Documentation Structure

- `api.md` - API reference and usage examples
- `deployment.md` - Deployment and production setup guide
- `README.md` - This overview document

## Features

- **API Integration**: Secure connection to Polymarket CLOB API
- **Account Management**: Real-time balance tracking and portfolio valuation
- **Order Management**: Active order tracking and historical analysis
- **Position Tracking**: Portfolio position monitoring with P&L calculation
- **Market Data**: Market discovery, price tracking, and order book analysis
- **Multi-Interface**: Both CLI and web interfaces supported
- **Proxy Support**: Global connectivity through HTTP/HTTPS proxies

## Requirements

- Python 3.13+
- Ethereum private key for authentication
- Optional: Polymarket API credentials for L2 authentication
- Optional: HTTP/HTTPS proxy for global access
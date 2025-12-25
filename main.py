"""
Main Entry Point

Simple entry point script for the Ace in the Hole trading system.
"""

import asyncio
from aceinthehole import TradingSystem
from aceinthehole.utils.logging import setup_logging


async def main():
    """Main entry point for the trading system."""
    setup_logging()
    
    # Create and initialize trading system
    system = TradingSystem()
    
    try:
        await system.initialize()
        print("Ace in the Hole Trading System initialized successfully!")
        print("Use 'uv run python -m aceinthehole --help' for CLI commands")
        print("Use 'uv run streamlit run src/aceinthehole/web/app.py' for web interface")
        
        # Show system status
        status = system.get_status()
        print(f"System Status: {status}")
        
    except Exception as e:
        print(f"Failed to initialize system: {e}")
    finally:
        await system.shutdown()


if __name__ == "__main__":
    asyncio.run(main())

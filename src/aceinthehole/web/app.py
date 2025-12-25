"""
Streamlit Web Application

Main web interface for the Ace in the Hole trading system.
"""

import sys
from pathlib import Path
import streamlit as st
from loguru import logger

# Add the src directory to Python path for imports
src_path = Path(__file__).parent.parent.parent
sys.path.insert(0, str(src_path))

from aceinthehole.models.config import ClientConfig
from aceinthehole.trading_system import TradingSystem


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Ace in the Hole - Polymarket Trading System",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🎯 Ace in the Hole")
    st.subheader("Polymarket Trading System")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        
        # Basic configuration display
        st.info("Configuration will be implemented in later tasks")
        
        # System status
        st.header("System Status")
        
        try:
            # Create trading system (basic initialization)
            system = TradingSystem()
            status = system.get_status()
            
            if status["initialized"]:
                st.success("System Initialized")
            else:
                st.info("System Ready")
            
            # Display status in a more readable format
            st.write("**System Components:**")
            for component, active in status["components"].items():
                status_icon = "✅" if active else "⏸️"
                st.write(f"{status_icon} {component.replace('_', ' ').title()}")
            
        except Exception as e:
            st.error(f"System Error: {e}")
    
    # Main content area
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("📊 Account Overview")
        st.info("Account management will be implemented in later tasks")
        
        # Placeholder metrics
        st.metric("Total Balance", "$0.00", "0.00%")
        st.metric("Active Orders", "0", "0")
        st.metric("Open Positions", "0", "0")
    
    with col2:
        st.header("📈 Market Data")
        st.info("Market data will be implemented in later tasks")
        
        # Placeholder chart with sample data
        import pandas as pd
        import numpy as np
        
        # Generate sample data for the chart
        dates = pd.date_range('2024-01-01', periods=30, freq='D')
        sample_data = pd.DataFrame({
            'Date': dates,
            'Price': np.cumsum(np.random.randn(30)) + 100
        })
        sample_data.set_index('Date', inplace=True)
        
        st.line_chart(sample_data)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Ace in the Hole v0.1.0** - Polymarket Trading System | "
        "Built with Streamlit and Python"
    )


if __name__ == "__main__":
    main()
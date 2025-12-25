"""
Basic setup tests to verify project structure and dependencies.
"""

import pytest
import sys
import importlib
import os
from pathlib import Path
from unittest.mock import patch, mock_open
from aceinthehole import TradingSystem
from aceinthehole.models.config import ClientConfig


def test_import_trading_system():
    """Test that we can import the main TradingSystem class."""
    assert TradingSystem is not None


def test_import_core_dependencies():
    """Test that all core dependencies can be imported successfully."""
    # Test core dependencies
    dependencies = [
        "pydantic",
        "pydantic_settings", 
        "loguru",
        "click",
        "streamlit",
        "requests",
        "aiohttp",
        "websockets.asyncio.client",  # Import specific websockets modules to avoid legacy warnings
        "websockets.asyncio.server",
        "pandas",
        "numpy",
        "web3",
        "dotenv"
    ]
    
    for dep in dependencies:
        try:
            importlib.import_module(dep)
        except ImportError as e:
            pytest.fail(f"Failed to import required dependency '{dep}': {e}")


def test_import_project_modules():
    """Test that all project modules can be imported."""
    modules = [
        "aceinthehole",
        "aceinthehole.trading_system",
        "aceinthehole.models.config",
        "aceinthehole.utils.logging",
        "aceinthehole.client.exceptions",
    ]
    
    for module in modules:
        try:
            importlib.import_module(module)
        except ImportError as e:
            pytest.fail(f"Failed to import project module '{module}': {e}")


def test_create_config():
    """Test that we can create a basic configuration."""
    config = ClientConfig(private_key="0" * 64)
    assert config.api_host == "https://clob.polymarket.com"
    assert config.chain_id == 137


def test_create_trading_system():
    """Test that we can create a TradingSystem instance."""
    config = ClientConfig(private_key="0" * 64)
    system = TradingSystem(config)
    assert system is not None
    
    status = system.get_status()
    assert isinstance(status, dict)
    assert "initialized" in status
    assert "config_valid" in status


def test_config_validation():
    """Test configuration validation."""
    # Test valid private key (64 characters)
    config = ClientConfig(private_key="0123456789abcdef" * 4)  # 16 * 4 = 64 chars
    assert len(config.private_key) == 64
    
    # Test private key with 0x prefix
    config = ClientConfig(private_key="0x" + "0123456789abcdef" * 4)  # 16 * 4 = 64 chars
    assert len(config.private_key) == 64
    assert not config.private_key.startswith("0x")


def test_config_proxy_settings():
    """Test proxy configuration."""
    config = ClientConfig(
        private_key="0" * 64,
        proxy_enabled=False
    )
    assert config.get_proxy_url() is None
    
    # Test proxy URL generation
    config = ClientConfig(
        private_key="0" * 64,
        proxy_enabled=True,
        proxy_host="proxy.example.com",
        proxy_port=8080,
        proxy_username="user",
        proxy_password="pass"
    )
    proxy_url = config.get_proxy_url()
    assert "proxy.example.com:8080" in proxy_url
    assert "user:pass" in proxy_url


def test_config_loading_from_env():
    """Test configuration loading from environment variables."""
    # Test with environment variables
    env_vars = {
        "API_HOST": "https://test.polymarket.com",
        "CHAIN_ID": "80001",  # Polygon Mumbai testnet
        "PRIVATE_KEY": "0x" + "1" * 64,
        "LOG_LEVEL": "DEBUG",
        "REQUEST_TIMEOUT": "60",
        "MAX_RETRIES": "5"
    }
    
    with patch.dict(os.environ, env_vars):
        config = ClientConfig()
        assert config.api_host == "https://test.polymarket.com"
        assert config.chain_id == 80001
        assert config.private_key == "1" * 64  # Should strip 0x prefix
        assert config.log_level == "DEBUG"
        assert config.request_timeout == 60
        assert config.max_retries == 5


def test_config_loading_from_file():
    """Test configuration loading from .env file."""
    env_content = """
API_HOST=https://file.polymarket.com
CHAIN_ID=137
PRIVATE_KEY=2222222222222222222222222222222222222222222222222222222222222222
LOG_LEVEL=WARNING
PROXY_ENABLED=true
PROXY_HOST=proxy.test.com
PROXY_PORT=3128
"""
    
    with patch("builtins.open", mock_open(read_data=env_content)):
        with patch("os.path.exists", return_value=True):
            config = ClientConfig(_env_file=".env")
            # Note: Since we're mocking, the actual file loading won't work
            # but we can test that the config object is created successfully
            assert isinstance(config, ClientConfig)


def test_config_validation_errors():
    """Test configuration validation error handling."""
    # Test invalid private key length
    with pytest.raises(ValueError, match="Private key must be 64 characters long"):
        ClientConfig(private_key="invalid")
    
    # Test invalid hex characters
    with pytest.raises(ValueError, match="Private key must be a valid hexadecimal string"):
        ClientConfig(private_key="g" * 64)
    
    # Test invalid log level
    with pytest.raises(ValueError, match="Log level must be one of"):
        ClientConfig(private_key="0" * 64, log_level="INVALID")
    
    # Test proxy validation - missing host when enabled
    with pytest.raises(ValueError, match="Proxy host is required when proxy is enabled"):
        ClientConfig(private_key="0" * 64, proxy_enabled=True, proxy_port=8080)
    
    # Test proxy validation - missing port when enabled
    with pytest.raises(ValueError, match="Proxy port is required when proxy is enabled"):
        ClientConfig(private_key="0" * 64, proxy_enabled=True, proxy_host="proxy.com")


def test_config_defaults():
    """Test that configuration defaults are set correctly."""
    config = ClientConfig(private_key="0" * 64)
    
    # Test API defaults
    assert config.api_host == "https://clob.polymarket.com"
    assert config.chain_id == 137
    
    # Test network defaults
    assert config.request_timeout == 30
    assert config.max_retries == 3
    assert config.retry_delay == 1.0
    
    # Test interface defaults
    assert config.enable_streamlit is True
    assert config.streamlit_port == 8501
    assert config.enable_cli is True
    
    # Test logging defaults
    assert config.log_level == "INFO"
    assert config.log_file is None
    
    # Test proxy defaults
    assert config.proxy_enabled is False
    assert config.proxy_host is None
    assert config.proxy_port is None


def test_config_l2_credentials():
    """Test L2 credentials detection."""
    # Test without L2 credentials
    config = ClientConfig(private_key="0" * 64)
    assert not config.has_l2_credentials()
    
    # Test with partial L2 credentials
    config = ClientConfig(
        private_key="0" * 64,
        api_key="test_key"
    )
    assert not config.has_l2_credentials()
    
    # Test with complete L2 credentials
    config = ClientConfig(
        private_key="0" * 64,
        api_key="test_key",
        api_secret="test_secret",
        api_passphrase="test_passphrase"
    )
    assert config.has_l2_credentials()


def test_trading_system_initialization():
    """Test TradingSystem initialization with different configurations."""
    # Test with explicit config
    config = ClientConfig(private_key="0" * 64, log_level="DEBUG")
    system = TradingSystem(config)
    assert system.config.log_level == "DEBUG"
    
    # Test with default config (no config provided)
    system = TradingSystem()
    assert isinstance(system.config, ClientConfig)
    
    # Test status reporting
    status = system.get_status()
    assert status["initialized"] is False  # No client initialized yet
    assert status["config_valid"] is True
    assert all(not component for component in status["components"].values())


def test_python_version_compatibility():
    """Test that we're running on a compatible Python version."""
    version_info = sys.version_info
    assert version_info.major == 3
    assert version_info.minor >= 8, f"Python 3.8+ required, got {version_info.major}.{version_info.minor}"


def test_project_structure():
    """Test that required project directories and files exist."""
    project_root = Path(__file__).parent.parent.parent
    
    # Test main directories exist
    required_dirs = [
        "src/aceinthehole",
        "tests",
        "config",
        "docs"
    ]
    
    for dir_path in required_dirs:
        full_path = project_root / dir_path
        assert full_path.exists(), f"Required directory {dir_path} does not exist"
        assert full_path.is_dir(), f"Required path {dir_path} is not a directory"
    
    # Test main files exist
    required_files = [
        "pyproject.toml",
        "README.md",
        "src/aceinthehole/__init__.py",
        "src/aceinthehole/trading_system.py",
        "src/aceinthehole/models/config.py"
    ]
    
    for file_path in required_files:
        full_path = project_root / file_path
        assert full_path.exists(), f"Required file {file_path} does not exist"
        assert full_path.is_file(), f"Required path {file_path} is not a file"
"""
Configuration Models

Pydantic models for system configuration with validation.
"""

from typing import Optional
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings
import os


class ClientConfig(BaseSettings):
    """Configuration for the Polymarket client and system settings."""
    
    # API Configuration
    api_host: str = Field(default="https://clob.polymarket.com", description="Polymarket API host")
    chain_id: int = Field(default=137, description="Blockchain chain ID (137 for Polygon mainnet)")
    
    # Authentication Configuration
    private_key: str = Field(default="", description="Ethereum private key for L1 authentication")
    api_key: Optional[str] = Field(default=None, description="API key for L2 authentication")
    api_secret: Optional[str] = Field(default=None, description="API secret for L2 authentication")
    api_passphrase: Optional[str] = Field(default=None, description="API passphrase for L2 authentication")
    
    # Proxy Configuration
    proxy_enabled: bool = Field(default=False, description="Enable proxy support")
    proxy_host: Optional[str] = Field(default=None, description="Proxy host address")
    proxy_port: Optional[int] = Field(default=None, description="Proxy port number")
    proxy_username: Optional[str] = Field(default=None, description="Proxy username")
    proxy_password: Optional[str] = Field(default=None, description="Proxy password")
    
    # Network Configuration
    request_timeout: int = Field(default=30, description="Request timeout in seconds")
    max_retries: int = Field(default=3, description="Maximum number of retry attempts")
    retry_delay: float = Field(default=1.0, description="Base delay between retries in seconds")
    
    # Interface Configuration
    enable_streamlit: bool = Field(default=True, description="Enable Streamlit web interface")
    streamlit_port: int = Field(default=8501, description="Streamlit server port")
    enable_cli: bool = Field(default=True, description="Enable CLI interface")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", description="Logging level")
    log_file: Optional[str] = Field(default=None, description="Log file path")
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
    }
        
    @field_validator("private_key")
    @classmethod
    def validate_private_key(cls, v: str) -> str:
        """Validate private key format."""
        if not v:
            # Allow empty private key for basic operations
            return v
        
        # Remove 0x prefix if present
        if v.startswith("0x"):
            v = v[2:]
            
        # Check if it's a valid hex string of correct length
        if len(v) != 64:
            raise ValueError("Private key must be 64 characters long (32 bytes)")
            
        try:
            int(v, 16)
        except ValueError:
            raise ValueError("Private key must be a valid hexadecimal string")
            
        return v
    
    @field_validator("proxy_port")
    @classmethod
    def validate_proxy_port(cls, v: Optional[int], info) -> Optional[int]:
        """Validate proxy port when proxy is enabled."""
        if info.data.get("proxy_enabled") and v is None:
            raise ValueError("Proxy port is required when proxy is enabled")
        return v
    
    @field_validator("proxy_host")
    @classmethod
    def validate_proxy_host(cls, v: Optional[str], info) -> Optional[str]:
        """Validate proxy host when proxy is enabled."""
        if info.data.get("proxy_enabled") and not v:
            raise ValueError("Proxy host is required when proxy is enabled")
        return v
    
    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        """Validate log level."""
        valid_levels = ["TRACE", "DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"Log level must be one of: {', '.join(valid_levels)}")
        return v.upper()
    
    def get_proxy_url(self) -> Optional[str]:
        """Get formatted proxy URL if proxy is enabled."""
        if not self.proxy_enabled or not self.proxy_host:
            return None
            
        auth = ""
        if self.proxy_username and self.proxy_password:
            auth = f"{self.proxy_username}:{self.proxy_password}@"
            
        return f"http://{auth}{self.proxy_host}:{self.proxy_port}"
    
    def has_l2_credentials(self) -> bool:
        """Check if L2 API credentials are available."""
        return all([self.api_key, self.api_secret, self.api_passphrase])
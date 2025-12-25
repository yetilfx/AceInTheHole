"""
Main CLI Entry Point

Click-based command line interface for the Ace in the Hole trading system.
"""

import click
from pathlib import Path
from typing import Optional

from aceinthehole.models.config import ClientConfig
from aceinthehole.utils.logging import setup_logging
from aceinthehole.client.exceptions import ConfigurationError


@click.group()
@click.option(
    "--config",
    type=click.Path(exists=True, path_type=Path),
    help="Path to configuration file"
)
@click.option(
    "--log-level",
    type=click.Choice(["TRACE", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]),
    default="INFO",
    help="Logging level"
)
@click.option(
    "--log-file",
    type=click.Path(path_type=Path),
    help="Path to log file"
)
@click.pass_context
def main(ctx: click.Context, config: Optional[Path], log_level: str, log_file: Optional[Path]) -> None:
    """
    Ace in the Hole - Polymarket Trading System
    
    A Python-based automated trading system for Polymarket prediction markets.
    """
    # Ensure context object exists
    ctx.ensure_object(dict)
    
    # Setup logging
    setup_logging(level=log_level, log_file=str(log_file) if log_file else None)
    
    # Load configuration
    try:
        if config and config.exists():
            # TODO: Load from config file when implemented
            ctx.obj["config"] = ClientConfig()
        else:
            ctx.obj["config"] = ClientConfig()
    except Exception as e:
        raise ConfigurationError(f"Failed to load configuration: {e}")


@main.command()
@click.pass_context
def version(ctx: click.Context) -> None:
    """Show version information."""
    from aceinthehole import __version__
    click.echo(f"Ace in the Hole v{__version__}")


@main.command()
@click.pass_context
def config_check(ctx: click.Context) -> None:
    """Check configuration validity."""
    config: ClientConfig = ctx.obj["config"]
    
    click.echo("Configuration Check:")
    click.echo(f"  API Host: {config.api_host}")
    click.echo(f"  Chain ID: {config.chain_id}")
    click.echo(f"  Private Key: {'✓ Set' if config.private_key else '✗ Missing'}")
    click.echo(f"  L2 Credentials: {'✓ Available' if config.has_l2_credentials() else '✗ Not configured'}")
    click.echo(f"  Proxy: {'✓ Enabled' if config.proxy_enabled else '✗ Disabled'}")
    click.echo(f"  Log Level: {config.log_level}")


if __name__ == "__main__":
    main()
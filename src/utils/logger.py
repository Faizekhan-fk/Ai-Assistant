"""
Logging utility for AI Assistant
Provides structured logging with file and console output
"""

import os
import sys
from pathlib import Path
from loguru import logger
from datetime import datetime

def setup_logger(log_level: str = "INFO", log_file: str = None) -> logger:
    """
    Setup application logging with both file and console output
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file (optional)
    
    Returns:
        Configured logger instance
    """
    
    # Remove default handler
    logger.remove()
    
    # Console handler with colors
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=log_level,
        colorize=True
    )
    
    # File handler
    if not log_file:
        log_dir = Path(__file__).parent.parent.parent / "logs"
        log_dir.mkdir(exist_ok=True)
        log_file = log_dir / "assistant.log"
    
    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=log_level,
        rotation="10 MB",
        retention="30 days",
        compression="zip"
    )
    
    # Add custom logging methods
    logger.success = lambda msg: logger.opt(colors=True).info(f"<green>✅ {msg}</green>")
    logger.error_critical = lambda msg: logger.opt(colors=True).error(f"<red>❌ {msg}</red>")
    logger.warning_important = lambda msg: logger.opt(colors=True).warning(f"<yellow>⚠️  {msg}</yellow>")
    
    return logger

def log_action(action: str, details: dict = None):
    """
    Log user actions for audit trail
    
    Args:
        action: Description of the action
        details: Additional details about the action
    """
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "details": details or {}
    }
    
    logger.info(f"ACTION: {action}", extra=log_entry)

def log_security_event(event: str, severity: str = "INFO", details: dict = None):
    """
    Log security-related events
    
    Args:
        event: Description of the security event
        severity: Severity level (INFO, WARNING, ERROR, CRITICAL)
        details: Additional details about the event
    """
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "security_event": event,
        "severity": severity,
        "details": details or {}
    }
    
    if severity == "CRITICAL":
        logger.critical(f"SECURITY: {event}", extra=log_entry)
    elif severity == "ERROR":
        logger.error(f"SECURITY: {event}", extra=log_entry)
    elif severity == "WARNING":
        logger.warning(f"SECURITY: {event}", extra=log_entry)
    else:
        logger.info(f"SECURITY: {event}", extra=log_entry)

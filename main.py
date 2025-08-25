#!/usr/bin/env python3
"""
Advanced AI Assistant - Main Entry Point
Comprehensive AI assistant with full system access capabilities
"""

import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.core.assistant import AIAssistant
from src.utils.logger import setup_logger
from src.config.config_manager import ConfigManager

def main():
    """Main entry point for the AI Assistant"""
    
    # Setup logging
    logger = setup_logger()
    logger.info("🤖 Starting Advanced AI Assistant...")
    
    try:
        # Load configuration
        config_manager = ConfigManager()
        config = config_manager.load_config()
        
        # Initialize AI Assistant
        assistant = AIAssistant(config)
        
        # Start the assistant
        print("=" * 60)
        print("🚀 ADVANCED AI ASSISTANT")
        print("=" * 60)
        print("Your intelligent assistant is ready!")
        print("Type 'help' for commands or 'exit' to quit")
        print("-" * 60)
        
        # Run interactive mode
        asyncio.run(assistant.run_interactive())
        
    except KeyboardInterrupt:
        logger.info("Assistant shutdown requested by user")
        print("\n👋 Goodbye! Assistant shutting down...")
        
    except Exception as e:
        logger.error(f"Critical error: {str(e)}")
        print(f"❌ Critical error: {str(e)}")
        return 1
        
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)

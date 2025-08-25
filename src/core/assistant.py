"""
Core AI Assistant Class
Main orchestrator for all AI assistant capabilities
"""

import asyncio
import os
import sys
import subprocess
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
from pathlib import Path

from ..config.config_manager import AppConfig
from ..modules.system_control import SystemController
from ..modules.data_entry import DataEntryManager
from ..modules.file_manager import FileManager
from ..modules.web_browser import WebBrowser
from ..modules.ai_engine import AIEngine
from ..utils.logger import setup_logger, log_action, log_security_event

class AIAssistant:
    """
    Advanced AI Assistant with full system access capabilities
    Provides comprehensive automation and assistance features
    """
    
    def __init__(self, config: AppConfig):
        """Initialize the AI Assistant with configuration"""
        self.config = config
        self.logger = setup_logger(config.logging.get('level', 'INFO'))
        self.running = False
        
        # Initialize modules
        self.system_controller = SystemController(config)
        self.data_entry_manager = DataEntryManager(config)
        self.file_manager = FileManager(config)
        self.web_browser = WebBrowser(config)
        self.ai_engine = AIEngine(config)
        
        # Command registry
        self.commands = {
            'help': self._show_help,
            'status': self._show_status,
            'config': self._show_config,
            'exit': self._exit_assistant,
            'quit': self._exit_assistant,
            
            # System commands
            'run': self._run_command,
            'execute': self._run_command,
            'cmd': self._run_command,
            'powershell': self._run_powershell,
            'ps': self._run_powershell,
            
            # File operations
            'create': self._create_file,
            'edit': self._edit_file,
            'read': self._read_file,
            'delete': self._delete_file,
            'copy': self._copy_file,
            'move': self._move_file,
            'list': self._list_files,
            'find': self._find_files,
            
            # Data entry
            'data': self._handle_data_entry,
            'excel': self._handle_excel,
            'csv': self._handle_csv,
            
            # Web operations
            'browse': self._browse_web,
            'search': self._web_search,
            'download': self._download_file,
            
            # AI operations
            'ask': self._ask_ai,
            'generate': self._generate_content,
            'analyze': self._analyze_content,
            'summarize': self._summarize_content,
            
            # Automation
            'automate': self._automate_task,
            'schedule': self._schedule_task,
            'macro': self._record_macro,
        }
        
        self.logger.info("AI Assistant initialized successfully")
    
    async def run_interactive(self):
        """Run the assistant in interactive mode"""
        self.running = True
        self.logger.info("Starting interactive mode")
        
        while self.running:
            try:
                # Get user input
                user_input = input("\n🤖 Assistant> ").strip()
                
                if not user_input:
                    continue
                
                # Log user input
                log_action("User Input", {"input": user_input})
                
                # Process command
                await self._process_command(user_input)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                self.running = False
                break
            except Exception as e:
                self.logger.error(f"Error processing command: {str(e)}")
                print(f"❌ Error: {str(e)}")
    
    async def _process_command(self, command_text: str):
        """Process user command"""
        parts = command_text.split()
        if not parts:
            return
        
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        # Check if it's a registered command
        if command in self.commands:
            try:
                await self.commands[command](args)
            except Exception as e:
                self.logger.error(f"Command execution error: {str(e)}")
                print(f"❌ Command failed: {str(e)}")
        else:
            # Try natural language processing
            await self._handle_natural_language(command_text)
    
    async def _handle_natural_language(self, text: str):
        """Handle natural language commands using AI"""
        try:
            print("🧠 Processing natural language request...")
            
            # Use AI to interpret the request
            response = await self.ai_engine.process_request(text)
            
            if response.get('action'):
                # Execute the interpreted action
                await self._execute_ai_action(response)
            else:
                # Just return the AI response
                print(f"🤖 {response.get('message', 'I understand, but I need more specific instructions.')}")
                
        except Exception as e:
            self.logger.error(f"Natural language processing error: {str(e)}")
            print(f"❌ I couldn't process that request: {str(e)}")
    
    async def _execute_ai_action(self, action_data: Dict[str, Any]):
        """Execute action determined by AI"""
        action_type = action_data.get('action')
        parameters = action_data.get('parameters', {})
        
        if action_type == 'system_command':
            await self._run_command([parameters.get('command', '')])
        elif action_type == 'file_operation':
            await self._handle_file_operation(parameters)
        elif action_type == 'data_entry':
            await self._handle_data_entry_operation(parameters)
        elif action_type == 'web_operation':
            await self._handle_web_operation(parameters)
        else:
            print(f"🤖 {action_data.get('message', 'Action completed')}")
    
    # Command implementations
    async def _show_help(self, args: List[str]):
        """Show help information"""
        help_text = """
🤖 AI Assistant Commands

GENERAL:
  help                    - Show this help
  status                  - Show system status
  config                  - Show configuration
  exit/quit               - Exit assistant

SYSTEM:
  run <command>           - Execute system command
  powershell <command>    - Execute PowerShell command
  
FILE OPERATIONS:
  create <file>           - Create new file
  edit <file>             - Edit file
  read <file>             - Read file content
  delete <file>           - Delete file
  copy <src> <dest>       - Copy file
  move <src> <dest>       - Move file
  list [directory]        - List files
  find <pattern>          - Find files

DATA ENTRY:
  data                    - Start data entry mode
  excel <file>            - Work with Excel file
  csv <file>              - Work with CSV file

WEB OPERATIONS:
  browse <url>            - Open webpage
  search <query>          - Web search
  download <url>          - Download file

AI OPERATIONS:
  ask <question>          - Ask AI question
  generate <content>      - Generate content
  analyze <text>          - Analyze content
  summarize <text>        - Summarize text

AUTOMATION:
  automate <task>         - Automate task
  schedule <task>         - Schedule task
  macro                   - Record macro

Or just type in natural language - I'll understand!
        """
        print(help_text)
    
    async def _show_status(self, args: List[str]):
        """Show system status"""
        status = {
            "timestamp": datetime.now().isoformat(),
            "running": self.running,
            "modules": {
                "system_controller": "active",
                "data_entry_manager": "active",
                "file_manager": "active",
                "web_browser": "active",
                "ai_engine": "active"
            },
            "config": {
                "safe_mode": self.config.security.safe_mode,
                "require_confirmation": self.config.security.require_confirmation
            }
        }
        
        print("📊 System Status:")
        print(json.dumps(status, indent=2))
    
    async def _show_config(self, args: List[str]):
        """Show current configuration"""
        config_info = {
            "ai_model": self.config.ai.default_model,
            "safe_mode": self.config.security.safe_mode,
            "allowed_directories": self.config.security.allowed_directories,
            "web_port": self.config.web.get('port', 8080)
        }
        
        print("⚙️  Configuration:")
        print(json.dumps(config_info, indent=2))
    
    async def _exit_assistant(self, args: List[str]):
        """Exit the assistant"""
        print("👋 Goodbye! Shutting down assistant...")
        self.running = False
    
    async def _run_command(self, args: List[str]):
        """Execute system command"""
        if not args:
            print("❌ Please specify a command to run")
            return
        
        command = ' '.join(args)
        
        # Security check
        if self.config.security.safe_mode:
            if any(restricted in command.lower() for restricted in self.config.security.restricted_commands):
                log_security_event(f"Blocked restricted command: {command}", "WARNING")
                print("🚫 Command blocked by security policy")
                return
        
        # Confirmation check
        if self.config.security.require_confirmation:
            confirm = input(f"⚠️  Execute command '{command}'? (y/N): ").lower().strip()
            if confirm != 'y':
                print("❌ Command cancelled")
                return
        
        try:
            print(f"🔄 Executing: {command}")
            result = await self.system_controller.execute_command(command)
            print(f"✅ Output:\\n{result}")
            log_action("System Command", {"command": command, "success": True})
            
        except Exception as e:
            self.logger.error(f"Command execution failed: {str(e)}")
            print(f"❌ Command failed: {str(e)}")
            log_action("System Command", {"command": command, "success": False, "error": str(e)})
    
    async def _run_powershell(self, args: List[str]):
        """Execute PowerShell command"""
        if not args:
            print("❌ Please specify a PowerShell command to run")
            return
        
        command = ' '.join(args)
        ps_command = f"powershell.exe -Command \"{command}\""
        await self._run_command([ps_command])
    
    # Additional methods would be implemented for other commands...
    # For brevity, I'll implement a few key ones
    
    async def _ask_ai(self, args: List[str]):
        """Ask AI a question"""
        if not args:
            print("❌ Please provide a question")
            return
        
        question = ' '.join(args)
        try:
            print("🧠 Thinking...")
            response = await self.ai_engine.ask_question(question)
            print(f"🤖 {response}")
            log_action("AI Query", {"question": question})
            
        except Exception as e:
            print(f"❌ AI request failed: {str(e)}")
    
    # Placeholder methods for other operations
    async def _create_file(self, args: List[str]):
        """Create a new file"""
        # Implementation would go here
        print("📝 File creation functionality - coming soon!")
    
    async def _handle_data_entry(self, args: List[str]):
        """Handle data entry operations"""
        # Implementation would go here
        print("📊 Data entry functionality - coming soon!")
    
    async def _browse_web(self, args: List[str]):
        """Browse web"""
        # Implementation would go here
        print("🌐 Web browsing functionality - coming soon!")
    
    async def _automate_task(self, args: List[str]):
        """Automate a task"""
        # Implementation would go here
        print("🤖 Task automation functionality - coming soon!")

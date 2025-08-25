#!/usr/bin/env python3
"""
Advanced AI Assistant - Simplified Version
Core functionality without heavy dependencies
"""

import asyncio
import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path
import yaml

class SimpleAIAssistant:
    """Simplified AI Assistant that works with minimal dependencies"""
    
    def __init__(self):
        self.running = False
        self.conversation_history = []
        
        # Load configuration
        try:
            with open('config.yaml', 'r') as f:
                self.config = yaml.safe_load(f)
        except:
            self.config = {'security': {'safe_mode': True, 'require_confirmation': True}}
        
        print("🤖 Simple AI Assistant initialized!")
    
    async def run_interactive(self):
        """Run the assistant in interactive mode"""
        self.running = True
        print("=" * 60)
        print("🚀 ADVANCED AI ASSISTANT (Simplified Mode)")
        print("=" * 60)
        print("Your intelligent assistant is ready!")
        print("Type 'help' for commands or 'exit' to quit")
        print("-" * 60)
        
        while self.running:
            try:
                user_input = input("\n🤖 Assistant> ").strip()
                
                if not user_input:
                    continue
                
                await self.process_command(user_input)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                self.running = False
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")
    
    async def process_command(self, command_text: str):
        """Process user command"""
        parts = command_text.split()
        if not parts:
            return
        
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        # Command routing
        if command in ['help', 'h']:
            self.show_help()
        elif command in ['exit', 'quit', 'q']:
            print("👋 Goodbye! Shutting down assistant...")
            self.running = False
        elif command in ['run', 'execute', 'cmd']:
            await self.run_command(args)
        elif command in ['dir', 'ls', 'list']:
            await self.list_files(args)
        elif command in ['status', 'info']:
            self.show_status()
        elif command == 'config':
            self.show_config()
        elif command == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
        elif command in ['create', 'touch']:
            await self.create_file(args)
        elif command in ['read', 'cat', 'type']:
            await self.read_file(args)
        elif command in ['pwd', 'cd']:
            if args:
                try:
                    os.chdir(' '.join(args))
                    print(f"📁 Changed directory to: {os.getcwd()}")
                except Exception as e:
                    print(f"❌ Could not change directory: {e}")
            else:
                print(f"📁 Current directory: {os.getcwd()}")
        else:
            # Try to interpret as natural language
            await self.handle_natural_language(command_text)
    
    def show_help(self):
        """Show available commands"""
        help_text = """
🤖 AI Assistant Commands (Simplified Mode)

GENERAL:
  help, h                 - Show this help
  status, info            - Show system status  
  config                  - Show configuration
  clear                   - Clear screen
  exit, quit, q           - Exit assistant

SYSTEM:
  run <command>           - Execute system command
  execute <command>       - Execute system command
  cmd <command>           - Execute system command
  
FILE OPERATIONS:
  dir, ls, list [path]    - List directory contents
  pwd                     - Show current directory
  cd <path>               - Change directory
  create <file>           - Create new file
  touch <file>            - Create new file
  read <file>             - Read file content
  cat <file>              - Read file content
  type <file>             - Read file content (Windows)

NATURAL LANGUAGE:
  Just type what you want to do in plain English!
  Examples:
    "open notepad"
    "show me the files"
    "create a text file called notes.txt"
    "run calculator"
        """
        print(help_text)
    
    def show_status(self):
        """Show system status"""
        status = {
            "timestamp": datetime.now().isoformat(),
            "running": self.running,
            "current_directory": os.getcwd(),
            "python_version": sys.version.split()[0],
            "platform": sys.platform,
            "safe_mode": self.config.get('security', {}).get('safe_mode', True)
        }
        
        print("📊 System Status:")
        print(json.dumps(status, indent=2))
    
    def show_config(self):
        """Show current configuration"""
        print("⚙️ Configuration:")
        print(json.dumps(self.config, indent=2))
    
    async def run_command(self, args):
        """Execute system command"""
        if not args:
            print("❌ Please specify a command to run")
            return
        
        command = ' '.join(args)
        
        # Security check
        if self.config.get('security', {}).get('safe_mode', True):
            dangerous_commands = ['format', 'del /f /q c:\\', 'rd /s /q', 'shutdown', 'restart']
            if any(dangerous in command.lower() for dangerous in dangerous_commands):
                print("🚫 Command blocked by security policy")
                return
        
        # Confirmation check
        if self.config.get('security', {}).get('require_confirmation', True):
            confirm = input(f"⚠️ Execute command '{command}'? (y/N): ").lower().strip()
            if confirm != 'y':
                print("❌ Command cancelled")
                return
        
        try:
            print(f"🔄 Executing: {command}")
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                output = result.stdout.strip() if result.stdout else "Command executed successfully"
                print(f"✅ Output:\n{output}")
            else:
                error = result.stderr.strip() if result.stderr else f"Command failed with code {result.returncode}"
                print(f"❌ Error:\n{error}")
                
        except subprocess.TimeoutExpired:
            print("❌ Command timed out after 30 seconds")
        except Exception as e:
            print(f"❌ Command execution failed: {str(e)}")
    
    async def list_files(self, args):
        """List directory contents"""
        path = ' '.join(args) if args else '.'
        
        try:
            if os.path.isdir(path):
                files = os.listdir(path)
                print(f"📁 Contents of {os.path.abspath(path)}:")
                print("-" * 40)
                
                for file in sorted(files):
                    full_path = os.path.join(path, file)
                    if os.path.isdir(full_path):
                        print(f"📁 {file}/")
                    else:
                        size = os.path.getsize(full_path)
                        print(f"📄 {file} ({size} bytes)")
            else:
                print(f"❌ '{path}' is not a directory")
                
        except Exception as e:
            print(f"❌ Could not list directory: {e}")
    
    async def create_file(self, args):
        """Create a new file"""
        if not args:
            print("❌ Please specify a filename")
            return
        
        filename = ' '.join(args)
        
        try:
            with open(filename, 'w') as f:
                f.write("# New file created by AI Assistant\n")
            print(f"✅ Created file: {filename}")
        except Exception as e:
            print(f"❌ Could not create file: {e}")
    
    async def read_file(self, args):
        """Read file content"""
        if not args:
            print("❌ Please specify a filename")
            return
        
        filename = ' '.join(args)
        
        try:
            with open(filename, 'r') as f:
                content = f.read()
            print(f"📄 Content of {filename}:")
            print("-" * 40)
            print(content)
        except Exception as e:
            print(f"❌ Could not read file: {e}")
    
    async def handle_natural_language(self, text):
        """Handle natural language commands"""
        text_lower = text.lower().strip()
        
        # Simple pattern matching for common requests
        if 'open' in text_lower and ('notepad' in text_lower or 'editor' in text_lower):
            await self.run_command(['notepad'])
        elif 'open' in text_lower and 'calculator' in text_lower:
            await self.run_command(['calc'])
        elif 'open' in text_lower and 'browser' in text_lower:
            await self.run_command(['start', 'chrome'])
        elif 'show' in text_lower and ('file' in text_lower or 'directory' in text_lower):
            await self.list_files([])
        elif 'create' in text_lower and 'file' in text_lower:
            # Try to extract filename
            words = text.split()
            if 'called' in words:
                idx = words.index('called')
                if idx + 1 < len(words):
                    filename = words[idx + 1]
                    await self.create_file([filename])
                    return
            print("📝 What would you like to name the file?")
            filename = input("Filename: ").strip()
            if filename:
                await self.create_file([filename])
        elif any(greeting in text_lower for greeting in ['hello', 'hi', 'hey']):
            print("👋 Hello! I'm your AI assistant. I can help you with system commands, file operations, and more. Type 'help' to see what I can do!")
        elif any(thanks in text_lower for thanks in ['thank', 'thanks']):
            print("😊 You're welcome! Happy to help. What else can I do for you?")
        elif 'help' in text_lower or 'what can you do' in text_lower:
            self.show_help()
        else:
            print(f"🤔 I understand you said: '{text}'")
            print("I'm still learning to understand natural language better.")
            print("Try using specific commands (type 'help') or be more direct:")
            print("- 'run <command>' to execute programs")
            print("- 'create <filename>' to create files")
            print("- 'list' to see directory contents")

def main():
    """Main entry point"""
    try:
        assistant = SimpleAIAssistant()
        asyncio.run(assistant.run_interactive())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Critical error: {str(e)}")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())

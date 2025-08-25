# 🤖 Advanced AI Assistant - Setup Guide

## 🚀 Quick Start

### 1. Installation
```bash
# Run the installation script
install.bat
```

### 2. Configure API Keys (Optional)
Edit `config.yaml` and add your API keys:
```yaml
ai:
  openai_api_key: "your-actual-openai-key-here"
  anthropic_api_key: "your-actual-anthropic-key-here"
```

### 3. Start the Assistant
```bash
# Run the start script
start.bat
```

## 📋 System Requirements

- **Windows 10/11** (Primary support)
- **Python 3.8+** (Required)
- **4GB RAM minimum** (8GB recommended)
- **Internet connection** (for AI APIs and web features)

## 🔧 Manual Installation

If the batch scripts don't work, follow these steps:

1. **Check Python Installation**
   ```bash
   python --version
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   ```

3. **Activate Environment**
   ```bash
   venv\Scripts\activate.bat
   ```

4. **Install Dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. **Run the Assistant**
   ```bash
   python main.py
   ```

## 🎯 Core Features

### System Commands
```
🤖 Assistant> run dir
🤖 Assistant> execute notepad
🤖 Assistant> powershell Get-Process
```

### Natural Language
```
🤖 Assistant> take a screenshot
🤖 Assistant> open calculator
🤖 Assistant> what processes are running?
🤖 Assistant> create a new text file called notes.txt
```

### File Operations
```
🤖 Assistant> create myfile.txt
🤖 Assistant> read config.yaml
🤖 Assistant> list files in Documents
```

### AI Questions
```
🤖 Assistant> ask what is machine learning?
🤖 Assistant> help me understand Python
```

## ⚙️ Configuration Options

### Security Settings
- `safe_mode`: Enable/disable command restrictions
- `require_confirmation`: Ask before executing dangerous commands
- `allowed_directories`: Restrict file operations to specific folders

### AI Settings  
- `default_model`: AI model to use (if APIs configured)
- `temperature`: Response creativity (0.0-1.0)
- `max_tokens`: Maximum response length

### Automation Settings
- `action_delay`: Pause between automated actions
- `screenshot_on_action`: Save screenshots during automation

## 🛡️ Security Features

### Built-in Protections
- Command blacklist for dangerous operations
- Directory access restrictions
- Action confirmation prompts
- Comprehensive audit logging
- Safe mode by default

### Dangerous Commands Blocked
- System format commands
- Mass file deletion
- Registry modifications
- Network security changes

## 🔌 Available Commands

### General
- `help` - Show all commands
- `status` - System status
- `config` - Show configuration  
- `exit` - Quit assistant

### System Control
- `run <command>` - Execute system command
- `powershell <command>` - Run PowerShell
- `screenshot` - Take screenshot
- `processes` - Show running processes

### File Management
- `create <file>` - Create new file
- `read <file>` - Read file content
- `delete <file>` - Delete file
- `copy <src> <dest>` - Copy file
- `list [dir]` - List directory contents

### AI Operations
- `ask <question>` - Ask AI question
- `generate <content>` - Generate content
- `analyze <text>` - Analyze content

## 🐛 Troubleshooting

### Common Issues

**1. Python not found**
- Install Python from https://python.org
- Make sure "Add to PATH" is checked during installation

**2. Permission errors**
- Run Command Prompt as Administrator
- Check Windows UAC settings

**3. Module import errors**
- Ensure virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

**4. API errors (if using AI APIs)**
- Verify API keys in config.yaml
- Check internet connection
- Ensure API credits/usage limits

### Getting Help
```
🤖 Assistant> help
🤖 Assistant> what can you do?
🤖 Assistant> explain your capabilities
```

## 🔄 Updating

To update the assistant:
1. Download new version
2. Copy your `config.yaml` (to preserve settings)
3. Run `install.bat` again
4. Restore your `config.yaml`

## ⚠️ Important Notes

### Safety First
- **Always review commands** before execution
- **Keep safe_mode enabled** for general use
- **Backup important data** before automation
- **Test in safe environment** first

### Performance
- The assistant monitors system resources
- May slow down during intensive operations
- Close unnecessary programs for best performance

### Privacy
- All actions are logged for audit purposes
- Conversation history is stored locally
- No data is sent to external services (unless using AI APIs)

## 🎯 Use Cases

### Data Entry Assistant
- Automate Excel/CSV data input
- Form filling automation
- Database data entry

### Development Helper
- File organization
- Code generation assistance
- Project setup automation

### System Administration
- Process monitoring
- File management
- System information gathering

### General Productivity
- Task automation
- Document processing  
- Research assistance

## 📞 Support

For issues or questions:
1. Check the logs in the `logs/` folder
2. Review this guide
3. Try safe mode if having permission issues
4. Check Python and dependency versions

---

## 🎉 You're Ready!

Your AI Assistant is now ready to help with:
- ✅ System commands and automation
- ✅ File and data management  
- ✅ Web operations and research
- ✅ AI-powered assistance
- ✅ Task scheduling and macros

**Start the assistant with `start.bat` and begin automating your workflow!**

"""
Configuration Manager for AI Assistant
Handles loading and validation of configuration settings
"""

import yaml
import os
from pathlib import Path
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class AIConfig:
    """AI configuration settings"""
    openai_api_key: str
    anthropic_api_key: str
    default_model: str
    temperature: float
    max_tokens: int

@dataclass
class SecurityConfig:
    """Security configuration settings"""
    require_confirmation: bool
    safe_mode: bool
    allowed_directories: list
    restricted_commands: list

@dataclass
class AppConfig:
    """Main application configuration"""
    ai: AIConfig
    security: SecurityConfig
    data_entry: Dict[str, Any]
    web: Dict[str, Any]
    logging: Dict[str, Any]
    automation: Dict[str, Any]

class ConfigManager:
    """Manages application configuration"""
    
    def __init__(self, config_path: str = None):
        self.config_path = config_path or self._get_default_config_path()
        self.config = None
    
    def _get_default_config_path(self) -> str:
        """Get default configuration file path"""
        return os.path.join(Path(__file__).parent.parent.parent, "config.yaml")
    
    def load_config(self) -> AppConfig:
        """Load configuration from file"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as file:
                config_data = yaml.safe_load(file)
            
            # Validate and create configuration objects
            ai_config = AIConfig(
                openai_api_key=config_data['ai']['openai_api_key'],
                anthropic_api_key=config_data['ai']['anthropic_api_key'],
                default_model=config_data['ai']['default_model'],
                temperature=config_data['ai']['temperature'],
                max_tokens=config_data['ai']['max_tokens']
            )
            
            security_config = SecurityConfig(
                require_confirmation=config_data['security']['require_confirmation'],
                safe_mode=config_data['security']['safe_mode'],
                allowed_directories=config_data['security']['allowed_directories'],
                restricted_commands=config_data['security']['restricted_commands']
            )
            
            self.config = AppConfig(
                ai=ai_config,
                security=security_config,
                data_entry=config_data['data_entry'],
                web=config_data['web'],
                logging=config_data['logging'],
                automation=config_data['automation']
            )
            
            return self.config
            
        except FileNotFoundError:
            raise Exception(f"Configuration file not found: {self.config_path}")
        except yaml.YAMLError as e:
            raise Exception(f"Error parsing configuration file: {e}")
        except KeyError as e:
            raise Exception(f"Missing configuration key: {e}")
    
    def save_config(self, config: AppConfig) -> None:
        """Save configuration to file"""
        config_dict = {
            'ai': {
                'openai_api_key': config.ai.openai_api_key,
                'anthropic_api_key': config.ai.anthropic_api_key,
                'default_model': config.ai.default_model,
                'temperature': config.ai.temperature,
                'max_tokens': config.ai.max_tokens
            },
            'security': {
                'require_confirmation': config.security.require_confirmation,
                'safe_mode': config.security.safe_mode,
                'allowed_directories': config.security.allowed_directories,
                'restricted_commands': config.security.restricted_commands
            },
            'data_entry': config.data_entry,
            'web': config.web,
            'logging': config.logging,
            'automation': config.automation
        }
        
        with open(self.config_path, 'w', encoding='utf-8') as file:
            yaml.dump(config_dict, file, default_flow_style=False, indent=2)
    
    def validate_config(self) -> bool:
        """Validate current configuration"""
        if not self.config:
            return False
            
        # Check required API keys
        if not self.config.ai.openai_api_key or self.config.ai.openai_api_key == "your-openai-api-key-here":
            print("⚠️  Warning: OpenAI API key not configured")
        
        if not self.config.ai.anthropic_api_key or self.config.ai.anthropic_api_key == "your-anthropic-api-key-here":
            print("⚠️  Warning: Anthropic API key not configured")
        
        return True

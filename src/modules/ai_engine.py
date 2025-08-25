"""
AI Engine Module
Handles AI processing and natural language understanding
"""

import asyncio
import json
import re
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..config.config_manager import AppConfig
from ..utils.logger import setup_logger

class AIEngine:
    """
    AI Engine for natural language processing and task interpretation
    Currently uses rule-based processing (can be extended with actual AI APIs)
    """
    
    def __init__(self, config: AppConfig):
        """Initialize AI Engine with configuration"""
        self.config = config
        self.logger = setup_logger()
        self.conversation_history = []
        
        # Intent patterns for command recognition
        self.intent_patterns = {
            'system_command': [
                r'run\s+(.+)', r'execute\s+(.+)', r'cmd\s+(.+)',
                r'start\s+(.+)', r'launch\s+(.+)', r'open\s+(.+)'
            ],
            'file_operation': [
                r'create\s+(?:file\s+)?(.+)', r'make\s+(?:file\s+)?(.+)',
                r'delete\s+(.+)', r'remove\s+(.+)',
                r'copy\s+(.+)\s+to\s+(.+)', r'move\s+(.+)\s+to\s+(.+)',
                r'read\s+(.+)', r'show\s+(?:me\s+)?(.+)',
                r'list\s+(?:files\s+in\s+)?(.+)', r'find\s+(.+)'
            ],
            'data_entry': [
                r'enter\s+data', r'data\s+entry', r'input\s+data',
                r'excel\s+(.+)', r'spreadsheet\s+(.+)', r'csv\s+(.+)'
            ],
            'web_operation': [
                r'browse\s+(.+)', r'open\s+website\s+(.+)', r'visit\s+(.+)',
                r'search\s+(?:for\s+)?(.+)', r'google\s+(.+)',
                r'download\s+(.+)'
            ],
            'automation': [
                r'automate\s+(.+)', r'schedule\s+(.+)', r'macro\s+(.+)',
                r'repeat\s+(.+)', r'do\s+(.+)\s+automatically'
            ],
            'information': [
                r'what\s+is\s+(.+)', r'tell\s+me\s+about\s+(.+)',
                r'explain\s+(.+)', r'help\s+(?:me\s+)?(?:with\s+)?(.+)',
                r'how\s+(?:do\s+I\s+)?(.+)', r'show\s+(?:me\s+)?(?:how\s+to\s+)?(.+)'
            ]
        }
        
        self.logger.info("AI Engine initialized")
    
    async def process_request(self, text: str) -> Dict[str, Any]:
        """
        Process natural language request and return action
        
        Args:
            text: Natural language input
            
        Returns:
            Dictionary with action and parameters
        """
        try:
            # Add to conversation history
            self.conversation_history.append({
                'timestamp': datetime.now().isoformat(),
                'input': text,
                'type': 'user'
            })
            
            # Detect intent
            intent, extracted_params = self._detect_intent(text)
            
            if intent:
                response = await self._generate_action_response(intent, extracted_params, text)
            else:
                response = await self._generate_conversational_response(text)
            
            # Add response to history
            self.conversation_history.append({
                'timestamp': datetime.now().isoformat(),
                'output': response,
                'type': 'assistant'
            })
            
            return response
            
        except Exception as e:
            self.logger.error(f"Request processing failed: {str(e)}")
            return {
                'message': f"I encountered an error processing your request: {str(e)}",
                'action': None
            }
    
    def _detect_intent(self, text: str) -> tuple:
        """
        Detect intent from text using pattern matching
        
        Args:
            text: Input text
            
        Returns:
            Tuple of (intent, extracted_parameters)
        """
        text_lower = text.lower().strip()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text_lower)
                if match:
                    return intent, match.groups()
        
        return None, []
    
    async def _generate_action_response(self, intent: str, params: tuple, original_text: str) -> Dict[str, Any]:
        """Generate response for actionable intents"""
        
        if intent == 'system_command':
            command = params[0] if params else original_text.replace('run ', '').replace('execute ', '')
            return {
                'action': 'system_command',
                'parameters': {'command': command},
                'message': f"I'll execute the command: {command}"
            }
        
        elif intent == 'file_operation':
            return {
                'action': 'file_operation',
                'parameters': {'operation': 'generic', 'target': params[0] if params else ''},
                'message': f"I'll help you with that file operation."
            }
        
        elif intent == 'data_entry':
            return {
                'action': 'data_entry',
                'parameters': {'mode': 'interactive'},
                'message': "I'll help you with data entry. What kind of data would you like to work with?"
            }
        
        elif intent == 'web_operation':
            target = params[0] if params else ''
            if 'search' in original_text.lower() or 'google' in original_text.lower():
                return {
                    'action': 'web_operation',
                    'parameters': {'operation': 'search', 'query': target},
                    'message': f"I'll search for: {target}"
                }
            else:
                return {
                    'action': 'web_operation',
                    'parameters': {'operation': 'browse', 'url': target},
                    'message': f"I'll open: {target}"
                }
        
        elif intent == 'automation':
            return {
                'action': 'automation',
                'parameters': {'task': params[0] if params else original_text},
                'message': f"I'll help you automate that task."
            }
        
        elif intent == 'information':
            return {
                'action': 'information',
                'parameters': {'query': params[0] if params else original_text},
                'message': await self._provide_information(params[0] if params else original_text)
            }
        
        return {
            'action': None,
            'message': "I understand you want me to help, but I need more specific instructions."
        }
    
    async def _generate_conversational_response(self, text: str) -> Dict[str, Any]:
        """Generate conversational response for non-actionable inputs"""
        
        # Simple rule-based responses
        text_lower = text.lower()
        
        if any(greeting in text_lower for greeting in ['hello', 'hi', 'hey', 'good morning', 'good afternoon']):
            return {
                'message': "Hello! I'm your AI assistant. I can help you with system commands, file operations, data entry, web browsing, and automation tasks. What would you like me to help you with?",
                'action': None
            }
        
        elif any(question in text_lower for question in ['how are you', 'how do you do']):
            return {
                'message': "I'm functioning well and ready to help! I have full access to your system and can assist with various tasks. What can I do for you today?",
                'action': None
            }
        
        elif any(thanks in text_lower for thanks in ['thank you', 'thanks', 'appreciate']):
            return {
                'message': "You're welcome! I'm always here to help. Let me know if you need anything else.",
                'action': None
            }
        
        elif 'capabilities' in text_lower or 'what can you do' in text_lower:
            return {
                'message': """I can help you with:
                
• System Commands - Execute any command or program
• File Management - Create, edit, delete, copy, move files
• Data Entry - Work with Excel, CSV, and other data formats  
• Web Operations - Browse websites, search, download files
• Automation - Automate repetitive tasks and create macros
• System Control - Take screenshots, click, type, control mouse/keyboard
• Process Management - Monitor and manage running programs
• AI Assistance - Answer questions and provide information

Just tell me what you need in plain English!""",
                'action': None
            }
        
        else:
            return {
                'message': "I'm not sure I understand that request. Try being more specific about what you'd like me to do, or type 'help' to see available commands.",
                'action': None
            }
    
    async def _provide_information(self, query: str) -> str:
        """Provide information response for knowledge queries"""
        
        query_lower = query.lower()
        
        if 'system' in query_lower or 'computer' in query_lower:
            return "I can help you with system information, running processes, resource monitoring, and system commands. What specific information do you need?"
        
        elif 'file' in query_lower:
            return "I can help you manage files - create, read, edit, delete, copy, move, and find files. I can also work with different file formats like text, Excel, CSV, etc."
        
        elif 'automation' in query_lower:
            return "I can automate tasks by recording macros, scheduling operations, and controlling your mouse and keyboard. I can also take screenshots and monitor system activity."
        
        elif 'web' in query_lower or 'internet' in query_lower:
            return "I can browse websites, perform web searches, download files, and extract information from web pages."
        
        else:
            return f"I can help you learn about {query}. Could you be more specific about what aspect you'd like to know about?"
    
    async def ask_question(self, question: str) -> str:
        """
        Direct question answering interface
        
        Args:
            question: Question to answer
            
        Returns:
            Answer string
        """
        try:
            response = await self.process_request(f"what is {question}")
            return response.get('message', "I'm not sure how to answer that question.")
            
        except Exception as e:
            self.logger.error(f"Question answering failed: {str(e)}")
            return f"I encountered an error: {str(e)}"
    
    def get_conversation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent conversation history"""
        return self.conversation_history[-limit:] if limit else self.conversation_history
    
    def clear_conversation_history(self) -> None:
        """Clear conversation history"""
        self.conversation_history = []
        self.logger.info("Conversation history cleared")

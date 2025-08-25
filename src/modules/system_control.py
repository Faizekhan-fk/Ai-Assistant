"""
System Controller Module
Handles system command execution and process management
"""

import asyncio
import subprocess
import os
import psutil
import threading
import time
from typing import Dict, Any, List, Optional, Tuple
from pathlib import Path

import pyautogui
import keyboard
import mouse
from ..config.config_manager import AppConfig
from ..utils.logger import setup_logger, log_security_event

class SystemController:
    """
    Handles system-level operations and command execution
    Provides safe system access with security controls
    """
    
    def __init__(self, config: AppConfig):
        """Initialize system controller with configuration"""
        self.config = config
        self.logger = setup_logger()
        self.running_processes = {}
        
        # Configure PyAutoGUI safety
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = config.automation.get('action_delay', 0.5)
        
        self.logger.info("System Controller initialized")
    
    async def execute_command(self, command: str, shell: bool = True, 
                            capture_output: bool = True, timeout: int = 30) -> str:
        """
        Execute system command asynchronously
        
        Args:
            command: Command to execute
            shell: Whether to use shell
            capture_output: Whether to capture output
            timeout: Command timeout in seconds
            
        Returns:
            Command output as string
        """
        try:
            # Security validation
            if not self._is_command_safe(command):
                raise PermissionError(f"Command blocked by security policy: {command}")
            
            # Execute command
            if os.name == 'nt':  # Windows
                process = await asyncio.create_subprocess_shell(
                    command,
                    stdout=subprocess.PIPE if capture_output else None,
                    stderr=subprocess.PIPE if capture_output else None,
                    shell=shell
                )
            else:  # Unix-like
                process = await asyncio.create_subprocess_shell(
                    command,
                    stdout=subprocess.PIPE if capture_output else None,
                    stderr=subprocess.PIPE if capture_output else None
                )
            
            # Wait for completion with timeout
            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(), timeout=timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                raise TimeoutError(f"Command timed out after {timeout} seconds")
            
            # Process results
            if process.returncode != 0:
                error_msg = stderr.decode() if stderr else f"Command failed with code {process.returncode}"
                raise RuntimeError(f"Command failed: {error_msg}")
            
            output = stdout.decode() if stdout else "Command executed successfully"
            return output.strip()
            
        except Exception as e:
            self.logger.error(f"Command execution failed: {str(e)}")
            raise
    
    def _is_command_safe(self, command: str) -> bool:
        """
        Check if command is safe to execute
        
        Args:
            command: Command to check
            
        Returns:
            True if command is safe, False otherwise
        """
        if not self.config.security.safe_mode:
            return True
        
        command_lower = command.lower().strip()
        
        # Check against restricted commands
        for restricted in self.config.security.restricted_commands:
            if restricted.lower() in command_lower:
                log_security_event(f"Blocked restricted command: {command}", "WARNING")
                return False
        
        # Additional safety checks
        dangerous_patterns = [
            'rm -rf /',
            'del /f /q c:\\',
            'format c:',
            'rd /s /q c:\\',
            'shutdown',
            'restart',
            '> /dev/null',
            'dd if=',
            'mkfs.',
            'fdisk'
        ]
        
        for pattern in dangerous_patterns:
            if pattern in command_lower:
                log_security_event(f"Blocked dangerous command pattern: {command}", "WARNING")
                return False
        
        return True
    
    async def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information"""
        try:
            system_info = {
                'platform': os.name,
                'cpu_count': psutil.cpu_count(),
                'cpu_percent': psutil.cpu_percent(interval=1),
                'memory': {
                    'total': psutil.virtual_memory().total,
                    'available': psutil.virtual_memory().available,
                    'percent': psutil.virtual_memory().percent
                },
                'disk': {
                    'total': psutil.disk_usage('/').total if os.name != 'nt' else psutil.disk_usage('C:\\').total,
                    'free': psutil.disk_usage('/').free if os.name != 'nt' else psutil.disk_usage('C:\\').free,
                    'percent': psutil.disk_usage('/').percent if os.name != 'nt' else psutil.disk_usage('C:\\').percent
                },
                'boot_time': psutil.boot_time(),
                'processes': len(psutil.pids())
            }
            
            return system_info
            
        except Exception as e:
            self.logger.error(f"Failed to get system info: {str(e)}")
            raise
    
    async def get_running_processes(self, filter_name: str = None) -> List[Dict[str, Any]]:
        """Get list of running processes"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    proc_info = proc.info
                    if filter_name and filter_name.lower() not in proc_info['name'].lower():
                        continue
                    processes.append(proc_info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            return processes
            
        except Exception as e:
            self.logger.error(f"Failed to get processes: {str(e)}")
            raise
    
    async def kill_process(self, pid: int) -> bool:
        """Kill process by PID"""
        try:
            process = psutil.Process(pid)
            process.terminate()
            
            # Wait for process to terminate
            process.wait(timeout=5)
            
            log_security_event(f"Terminated process PID: {pid}", "INFO")
            return True
            
        except psutil.NoSuchProcess:
            raise ValueError(f"No process found with PID: {pid}")
        except psutil.TimeoutExpired:
            # Force kill if terminate didn't work
            process.kill()
            log_security_event(f"Force killed process PID: {pid}", "WARNING")
            return True
        except Exception as e:
            self.logger.error(f"Failed to kill process {pid}: {str(e)}")
            raise
    
    def take_screenshot(self, filepath: str = None) -> str:
        """Take screenshot of the desktop"""
        try:
            if not filepath:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filepath = f"screenshot_{timestamp}.png"
            
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            self.logger.info(f"Screenshot saved: {filepath}")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Screenshot failed: {str(e)}")
            raise
    
    def click_screen(self, x: int, y: int, button: str = 'left', clicks: int = 1) -> None:
        """Click on screen coordinates"""
        try:
            if button.lower() == 'left':
                pyautogui.click(x, y, clicks=clicks)
            elif button.lower() == 'right':
                pyautogui.rightClick(x, y)
            elif button.lower() == 'middle':
                pyautogui.middleClick(x, y)
            
            log_security_event(f"Screen click at ({x}, {y}) with {button} button", "INFO")
            
        except Exception as e:
            self.logger.error(f"Screen click failed: {str(e)}")
            raise
    
    def type_text(self, text: str, interval: float = 0.01) -> None:
        """Type text using keyboard automation"""
        try:
            pyautogui.write(text, interval=interval)
            log_security_event(f"Typed text: {text[:50]}{'...' if len(text) > 50 else ''}", "INFO")
            
        except Exception as e:
            self.logger.error(f"Text typing failed: {str(e)}")
            raise
    
    def press_keys(self, keys: List[str]) -> None:
        """Press keyboard keys"""
        try:
            if len(keys) == 1:
                pyautogui.press(keys[0])
            else:
                pyautogui.hotkey(*keys)
            
            log_security_event(f"Pressed keys: {'+'.join(keys)}", "INFO")
            
        except Exception as e:
            self.logger.error(f"Key press failed: {str(e)}")
            raise
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5) -> None:
        """Move mouse to coordinates"""
        try:
            pyautogui.moveTo(x, y, duration=duration)
            
        except Exception as e:
            self.logger.error(f"Mouse move failed: {str(e)}")
            raise
    
    async def start_application(self, app_path: str, args: List[str] = None) -> int:
        """Start application and return process ID"""
        try:
            command = [app_path]
            if args:
                command.extend(args)
            
            # Security check
            if not self._is_command_safe(' '.join(command)):
                raise PermissionError("Application blocked by security policy")
            
            process = await asyncio.create_subprocess_exec(
                *command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.running_processes[process.pid] = process
            log_security_event(f"Started application: {app_path} (PID: {process.pid})", "INFO")
            
            return process.pid
            
        except Exception as e:
            self.logger.error(f"Failed to start application: {str(e)}")
            raise
    
    async def monitor_system_resources(self, duration: int = 60) -> Dict[str, Any]:
        """Monitor system resources for specified duration"""
        try:
            samples = []
            start_time = time.time()
            
            while time.time() - start_time < duration:
                sample = {
                    'timestamp': time.time(),
                    'cpu_percent': psutil.cpu_percent(),
                    'memory_percent': psutil.virtual_memory().percent,
                    'disk_io': psutil.disk_io_counters()._asdict() if psutil.disk_io_counters() else {},
                    'network_io': psutil.net_io_counters()._asdict()
                }
                samples.append(sample)
                
                await asyncio.sleep(1)  # Sample every second
            
            return {
                'duration': duration,
                'samples': samples,
                'summary': self._calculate_resource_summary(samples)
            }
            
        except Exception as e:
            self.logger.error(f"Resource monitoring failed: {str(e)}")
            raise
    
    def _calculate_resource_summary(self, samples: List[Dict]) -> Dict[str, Any]:
        """Calculate summary statistics from resource samples"""
        if not samples:
            return {}
        
        cpu_values = [s['cpu_percent'] for s in samples]
        memory_values = [s['memory_percent'] for s in samples]
        
        return {
            'cpu': {
                'min': min(cpu_values),
                'max': max(cpu_values),
                'avg': sum(cpu_values) / len(cpu_values)
            },
            'memory': {
                'min': min(memory_values),
                'max': max(memory_values),
                'avg': sum(memory_values) / len(memory_values)
            }
        }

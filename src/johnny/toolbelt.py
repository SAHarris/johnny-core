import json
import subprocess
import os

class ToolBelt:
    """
    The Hands of Johnny. 
    Executes raw commands parsed from the Brain's output.
    """
    
    def __init__(self):
        # ANSI Color Codes for Standard Lib UI
        self.CYAN = '\033[96m'
        self.GREEN = '\033[92m'
        self.RED = '\033[91m'
        self.RESET = '\033[0m'

    def run(self, command_data):
        """
        Executes a validated JSON command dictionary.
        """
        tool = command_data.get("tool")
        args = command_data.get("args", "")
        reason = command_data.get("reason", "No reason given")
        
        return self._dispatch(tool, args, reason)

    def _dispatch(self, tool, args, reason):
        """Routing logic"""
        
        print(f"\n{self.CYAN}--- MISSION ACTION ---{self.RESET}")
        print(f"Goal:   {reason}")
        print(f"Action: {self.GREEN}{tool} -> {args}{self.RESET}")
        
        # The Permission Gate
        confirm = input(f"{self.RED}Authorize? [y/N]: {self.RESET}").lower()
        if confirm != 'y':
            return "User denied action."

        if tool == "run_cmd" or tool == "shell":
            return self._exec_shell(args)
        elif tool == "read_file":
            return self._read_file(args)
        elif tool == "write_file":
            return self._write_file(args)
        else:
            return f"Unknown tool: {tool}"

    def _exec_shell(self, command):
        try:
            # shell=True is generally required for complex commands
            result = subprocess.getoutput(command)
            return f"STDOUT:\n{result}"
        except Exception as e:
            return f"Error executing shell: {e}"

    def _read_file(self, path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"

    def _write_file(self, args):
        """
        Writes content to a file. 
        Expects args to be a dict: {'path': '...', 'content': '...'}
        """
        try:
            # Handle cases where args might be a string (error handling)
            if not isinstance(args, dict):
                return "Error: write_file expects a dictionary with 'path' and 'content'"

            path = args.get("path")
            content = args.get("content")

            if not path or content is None:
                return "Error: Missing 'path' or 'content' in arguments."

            # Security: Prevent directory traversal
            if ".." in path or path.startswith("/"):
                 return "Error: Access denied. You can only write to local folders."
            
            # Auto-create directories if they don't exist
            folder = os.path.dirname(path)
            if folder and not os.path.exists(folder):
                os.makedirs(folder)
                
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            return f"Success: File '{path}' written."
        except Exception as e:
            return f"Error writing file: {e}"
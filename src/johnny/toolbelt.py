import json
import subprocess
import os

class ToolBelt:
    """
    The Hands of Johnny. 
    Executes raw commands parsed from the Brain's output.
    """
    
    def __init__(self):
        # ANSI Color Codes
        self.CYAN = '\033[96m'
        self.GREEN = '\033[92m'
        self.RED = '\033[91m'
        self.RESET = '\033[0m'

    def run(self, command_data):
        tool = command_data.get("tool")
        args = command_data.get("args", "")
        reason = command_data.get("reason", "No reason given")
        return self._dispatch(tool, args, reason)

    def _dispatch(self, tool, args, reason):
        print(f"\n{self.CYAN}--- MISSION ACTION ---{self.RESET}")
        print(f"Goal:   {reason}")
        print(f"Action: {self.GREEN}{tool} -> {args}{self.RESET}")
        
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
        # FIX: Unwrap dictionary if the LLM tries to be fancy
        if isinstance(command, dict):
            # Try to grab the command from common keys
            command = command.get("command") or command.get("cmd") or ""
        
        try:
            # str(command) ensures we don't crash if it's still weird
            result = subprocess.getoutput(str(command))
            return f"STDOUT:\n{result}"
        except Exception as e:
            return f"Error executing shell: {e}"

    def _read_file(self, path):
        # FIX: Unwrap dictionary here too just in case
        if isinstance(path, dict):
            path = path.get("path") or path.get("filename") or ""

        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"

    def _write_file(self, args):
        try:
            # Handle mixed input types (String vs Dict)
            if not isinstance(args, dict):
                return "Error: write_file expects a dictionary: {'path': '...', 'content': '...'}"

            path = args.get("path")
            content = args.get("content")

            if not path or content is None:
                return "Error: Missing 'path' or 'content'."

            if ".." in path or path.startswith("/"):
                 return "Error: Access denied. Local folders only."
            
            # Auto-create directories
            folder = os.path.dirname(path)
            if folder and not os.path.exists(folder):
                os.makedirs(folder)
                
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            return f"Success: File '{path}' written."
        except Exception as e:
            return f"Error writing file: {e}"
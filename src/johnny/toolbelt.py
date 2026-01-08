import json
import subprocess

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

        if tool == "shell":
            return self._exec_shell(args)
        elif tool == "read_file":
            return self._read_file(args)
        elif tool == "write_file":
            return "Write function pending implementation."
        else:
            return f"Unknown tool: {tool}"

    def _exec_shell(self, command):
        try:
            # For Windows compatibility (since you are testing on Windows now),
            # we add shell=True. On Linux, this is standard.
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
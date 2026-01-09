import sys
import argparse
import os
from .brain import GeminiClient
from .parser import JsonBunker
from .toolbelt import ToolBelt

SYSTEM_PROMPT = """
You are JOHNNY, a System Agent running in a standard Python environment.
You are "Zero Dependency" - you use standard libraries only.

TOOLS AVAILABLE:
1. run_cmd(command): Executes a shell command. Returns stdout/stderr.
2. read_file(path): Reads a local file.
3. write_file(args): Writes text to a file. args must be {"path": "filename", "content": "text"}.

PROTOCOL:
- To use a tool, output a JSON block: {"tool": "tool_name", "args": {...}}
- Chain your actions. If you write a python script, run it immediately to verify it.
- Your goal is to be self-sufficient.
"""

def load_config():
    """
    Locate and read the API key from config/johnny.conf
    """
    # 1. Find the file (relative to this script)
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    config_path = os.path.join(base_dir, "config", "johnny.conf")
    
    api_key = None

    # 2. Try reading the file
    if os.path.exists(config_path):
        try:
            with open(config_path, "r") as f:
                for line in f:
                    if line.startswith("GEMINI_API_KEY="):
                        api_key = line.strip().split("=", 1)[1]
                        break
        except Exception as e:
            print(f"[!] Error reading config file: {e}")

    # 3. Fallback to Environment Variable if file fails
    if not api_key:
        api_key = os.environ.get("GEMINI_API_KEY")

    return api_key

def cmd_mission(args):
    """Handler for the 'mission' command"""
    print(f"[*] Johnny Initialized. Mission: {args.objective}")
    
    # LOAD KEY
    key = load_config()
    if not key:
        print("[!] Error: GEMINI_API_KEY not found in config/johnny.conf or environment.")
        print(f"    Expected config at: config/johnny.conf")
        return

    brain = GeminiClient(key)
    toolbelt = ToolBelt()
    
    # THINK
    print("[*] Contacting Wreck-Gar...")
    response = brain.think(args.objective, system_instruction=SYSTEM_PROMPT)

    # [DEBUG DIAGNOSTICS] Uncomment to see raw AI response before parsing
    # print(f"\n[DEBUG] RAW BRAIN OUTPUT:\n{response}\n[DEBUG] END OUTPUT\n")
    
    # PARSE
    status, payload = JsonBunker.extract_and_parse(response)
    
    if status == "SUCCESS":
        # ACT
        result = toolbelt.run(payload)
        print(f"\n[*] Result:\n{result}")
    elif status == "NO_JSON":
        # CHAT
        print(f"\nJohnny says: {payload}")
    else:
        # ERROR
        print(f"\n[!] Parse Error: {payload}")


def main():
    parser = argparse.ArgumentParser(description="Johnny: Software on Demand Agent")
    subparsers = parser.add_subparsers(title="Commands", dest="command")

    p_mission = subparsers.add_parser("mission", help="Assign a new objective")
    p_mission.add_argument("objective", type=str, help="Natural language instruction")
    p_mission.set_defaults(func=cmd_mission)

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
        
    args = parser.parse_args()
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
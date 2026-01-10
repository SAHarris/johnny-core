import sys
import json
import re
from src.johnny.brain import Brain
from src.johnny.toolbelt import ToolBelt

# --- CONFIGURATION ---
SYSTEM_PROMPT = """
You are JOHNNY, an Autonomous System Agent.

CAPABILITIES:
1. run_cmd(command): Execute shell commands.
2. read_file(path): Read local files.
3. write_file(args): Write files. args={'path': '...', 'content': '...'}

PROTOCOL:
- To Act: Output a SINGLE JSON block: {"tool": "name", "args": ...}
- To Speak: Just type plain text.
- If you run a command, I will immediately give you the output.
- Always verify your work.
"""

def extract_json(text):
    """Finds the first JSON block in the text."""
    try:
        # Regex to find content between { and }
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        return None
    return None

def main():
    # 1. Boot Components
    print("[*] Connecting Neural Net...")
    brain = Brain()
    toolbelt = ToolBelt()

    # 2. Ingest Mission
    if len(sys.argv) < 2:
        print("Usage: python3 -m src.johnny.spine mission 'Do X'")
        return
    
    mission = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1] # Handle arg parsing
    
    # 3. Prime the Brain
    # We send the System Prompt + Mission as the first message
    initial_packet = f"{SYSTEM_PROMPT}\n\nCURRENT MISSION: {mission}"
    print(f"[*] Mission: {mission}")
    
    response = brain.think(initial_packet)

    # 4. The Loop
    while True:
        print(f"\nJohnny: {response}")

        # Check for Tool Call
        cmd = extract_json(response)
        
        if cmd:
            # --- AGENT ACTING ---
            # The toolbelt handles the "Authorize [y/N]" check internally
            result = toolbelt.run(cmd)
            
            # Feed the observation back to the brain
            print(f"[*] Feeding observation back to Johnny...")
            response = brain.think(f"OBSERVATION: {result}")
        
        else:
            # --- AGENT TALKING ---
            # No tool found, he's talking to us or waiting.
            user_input = input("\nYour Reply (or 'exit'): ")
            if user_input.lower() in ['exit', 'quit']:
                break
            
            response = brain.think(user_input)

if __name__ == "__main__":
    main()
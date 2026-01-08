import json
import re

class JsonBunker:
    """
    A defensive wrapper around json.loads to handle
    sloppy LLM output (markdown blocks, extra text, etc).
    """
    
    @staticmethod
    def extract_and_parse(text):
        """
        Attempts to find and parse a JSON object from a raw string.
        Returns: (status_code, data_or_error_message)
        """
        if not text:
            return "ERROR", "Empty input received."

        # 1. STRIP MARKDOWN WRAPPERS
        # LLMs love to wrap code in ```json ... ```
        # We remove lines starting with ```
        clean_text = re.sub(r'^```[a-z]*$', '', text, flags=re.MULTILINE).strip()
        clean_text = clean_text.replace('```', '') # Catch stragglers

        # 2. HUNT FOR THE BRACES
        # The JSON might be buried in text: "Here is your tool: { ... }"
        # We look for the first '{' and the last '}'
        start_idx = clean_text.find('{')
        end_idx = clean_text.rfind('}')

        if start_idx == -1 or end_idx == -1:
            # No brackets found = No JSON payload
            return "NO_JSON", text

        # Extract just the JSON candidate
        candidate = clean_text[start_idx : end_idx + 1]

        # 3. ATTEMPT PARSE
        try:
            data = json.loads(candidate)
            
            # 4. SCHEMA VALIDATION (Basic)
            # We expect specific keys for our protocol
            if "tool" not in data:
                return "ERROR", "JSON found, but missing 'tool' key."
                
            return "SUCCESS", data

        except json.JSONDecodeError as e:
            # 5. DIAGNOSTICS
            # We failed. Return the error so the Brain can retry or log it.
            return "PARSE_ERROR", f"Invalid syntax at line {e.lineno}: {e.msg}\nCandidate: {candidate}"
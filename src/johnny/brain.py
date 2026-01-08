import urllib.request
import urllib.error
import json
import os

# Constants
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

class GeminiClient:
    def __init__(self, api_key=None):
        # 1. Secure the Key
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            # We don't crash yet, we just warn. Spine handles the exit.
            self.api_key = None

    def think(self, prompt, system_instruction=None):
        """
        Sends a prompt to Gemini using only the standard library.
        Returns the raw text response.
        """
        if not self.api_key:
            return "Error: Missing GEMINI_API_KEY environment variable."

        # 2. Construct the Payload (The Request Body)
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 2048,
            }
        }

        # Add System Instruction if provided (context injection)
        if system_instruction:
            payload["systemInstruction"] = {
                "parts": [{"text": system_instruction}]
            }

        data = json.dumps(payload).encode('utf-8')

        # 3. Build the Request
        url = f"{GEMINI_API_URL}?key={self.api_key}"
        
        # [DEBUG DIAGNOSTICS] Uncomment to verify connection details
        # print(f"[DEBUG] URL: {url}") 
        # print(f"[DEBUG] Key Length: {len(self.api_key)}")

        req = urllib.request.Request(
            url, 
            data=data, 
            headers={'Content-Type': 'application/json'}
        )

        # 4. Execute (The Transmission)
        try:
            with urllib.request.urlopen(req) as response:
                response_body = response.read().decode('utf-8')
                result = json.loads(response_body)
                
                # 5. Extraction
                try:
                    text = result['candidates'][0]['content']['parts'][0]['text']
                    return text
                except (KeyError, IndexError):
                    return "Error: Gemini returned an unintelligible response."

        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            return f"Brain Error ({e.code}): {error_body}"
            
        except urllib.error.URLError as e:
            return f"Connection Error: {e.reason}"
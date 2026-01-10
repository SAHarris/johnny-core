import os
import google.generativeai as genai

class Brain:
    def __init__(self):
        self.api_key = self._load_key()
        genai.configure(api_key=self.api_key)
        # Using 1.5 Flash for speed/cost, or Pro for smarts. 
        # Ensure your API key supports the model you choose.
        self.model = genai.GenerativeModel('gemini-2.5-flash') 
        self.chat = self.model.start_chat(history=[])

    def _load_key(self):
        try:
            # Try loading from config file first
            with open("config/johnny.conf", "r") as f:
                for line in f:
                    if line.startswith("GEMINI_API_KEY"):
                        return line.strip().split("=")[1]
        except FileNotFoundError:
            pass
        
        # Fallback to environment variable
        return os.getenv("GEMINI_API_KEY")

    def think(self, message):
        """
        Sends a message to the model and returns the text response.
        Maintains chat history automatically via the chat object.
        """
        try:
            response = self.chat.send_message(message)
            return response.text
        except Exception as e:
            return f"Brain Error: {e}"
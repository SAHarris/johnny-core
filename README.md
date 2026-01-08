# JOHNNY: The Zero-Dependency System Agent

Johnny is a Python-based AI agent designed to live off the land. He requires **no external libraries** (no `pip install`), running entirely on the Python Standard Library and the Gemini API.

## 🧠 Core Philosophy
1.  **Zero Friction:** If Python 3 is installed, Johnny runs. No venvs, no requirements.txt.
2.  **Standard Lib Only:** We use `urllib` instead of `requests`, `json` instead of `pydantic`.
3.  **Gemini Native:** Powered by Google's Gemini 2.5 Flash for high-speed, low-latency reasoning.

## ⚡ Current Status: Phase 1 (The Spine)
* [x] **Brain:** Native `urllib` client for Gemini 2.5 Flash.
* [x] **Spine:** CLI entry point with secure config management.
* [x] **Hands:** Basic `subprocess` execution and file reading.
* [x] **Parser:** `JsonBunker` for robust JSON extraction from LLM chatter.

## 🗺️ Roadmap

### Phase 2: The Warehouse (Next)
* Implement `/opt/johnny/warehouse` logic.
* Dynamic tool loading (Johnny writes his own tools).
* Persistent memory (simple JSON/SQLite based logs).

### Phase 3: The Factory
* Self-correction loops (Johnny fixes his own syntax errors).
* "Cloud Coding" via GitHub API (pushing his own updates).

## 🛠️ Usage
1.  **Configure:**
    Create `config/johnny.conf`:
    ```ini
    GEMINI_API_KEY=your_key_here
    ```
2.  **Run:**
    ```bash
    python -m src.johnny.spine mission "Who are you?"
    ```
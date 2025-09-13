# AI Safety & Privacy Reviewer Prompt Generator

## Demo

![AI Safety Prompt Generator Demo](<div>
    <a href="https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b">
      <p>PyCharm ai_safety_prompt_generator: Sept2025 - Watch Video</p>
    </a>
    <a href="https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b">
      <img style="max-width:350px;" src="https://cdn.loom.com/sessions/thumbnails/e170a8db26004664a87d7fd4faa32a5b-4a2c58aa2e2028e6-full-play.gif">
    </a>
  </div>)
See the AI Safety Prompt Generator in action with this walkthrough video.
## Description
This Python terminal app generates customized AI safety and privacy reviewer prompts based on user input or command-line arguments. It follows NIST AI RMF guidelines, OWASP LLM Top-10 risks, and HIPAA data-minimization principles.

## Requirements
- Python 3.6 or higher
- No external dependencies (uses a Python standard library only)

## Setup

### 1. Clone and navigate to the project directory
```bash
git clone <repository-url>
cd ai_terminal_prompt_main
```

### 2. Create a virtual environment (recommended)
```bash
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### 3. Install dependencies (optional)
```bash
pip install -r requirements.txt
```
*Note: This project uses only Python standard library, so no external packages will be installed.*

### 4. Make the script executable (macOS/Linux only)
The script already includes the shebang line `#!/usr/bin/env python3`.

Make it executable:
```bash
chmod +x ai_safety_prompt_generator.py
```

### 5. (Optional) Create a shell alias for easy access
Add to your shell config (`~/.bashrc`, `~/.zshrc`, etc.):
```bash
alias aisafety='python /path/to/ai_terminal_prompt_main/ai_safety_prompt_generator.py'
```

Reload shell config:
```bash
source ~/.zshrc  # or ~/.bashrc
```

## Usage

### Basic Usage
```bash
python ai_safety_prompt_generator.py
```

### With Command-line Arguments
```bash
python ai_safety_prompt_generator.py --country US --context "Testing" \
--data_types "PII" --sharing "private" --risk_tolerance low
```

### If Made Executable (macOS/Linux)
```bash
./ai_safety_prompt_generator.py
```

### Using Alias (if configured)
```bash
aisafety
```

### Command-line Arguments
- `--country`: Country or region (default: "US")
- `--context`: Context for the prompt/output use (default: "Healthcare chatbot")
- `--data_types`: Data types like PII, financial, health, client secrets (default: "PII, PHI")
- `--sharing`: Sharing scope—"private," "internal team", or "public web" (default: "internal team")
- `--risk_tolerance`: Risk tolerance - "low", "med", or "high" (default: "low")

### Interactive Mode
Run without arguments to be prompted for each input with sensible defaults.

### Help
View all available options:
```bash
python ai_safety_prompt_generator.py --help
```

## Example Output
The generated prompt will include:
- Pre-check analysis identifying sensitive data and OWASP LLM risks
- Risk scoring table (Severity × Likelihood)
- Redaction and rewrite recommendations
- 5 tailored safety controls
- Final safe version with user checklist

## Features
- Validated input with limited retries
- Command-line arguments with normalization
- Clear error messages and graceful exit on invalid arguments
- Robust user input prompts with defaults
- Graceful handling of KeyboardInterrupt (Ctrl+C)
- File saving with error handling

## File Structure
```
ai_terminal_prompt_main/
├── ai_safety_prompt_generator.py
├── requirements.txt
└── README.md
```

## Deactivating Virtual Environment
When you're done working with the project:
```bash
deactivate
```

## Quick Start
```bash
# Clone and navigate to project
git clone <repository-url>
cd ai_terminal_prompt_main

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Run the script
python ai_safety_prompt_generator.py
```

# AI Safety & Privacy Reviewer Prompt Generator

[![Demo Video](https://cdn.loom.com/sessions/thumbnails/e170a8db26004664a87d7fd4faa32a5b-4a2c58aa2e2028e6-full-play.gif)](https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b)  
Watch the full demo video [here](https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b).

---

## Overview

A Python terminal application that generates **custom AI safety and privacy reviewer prompts**.  
This tool aligns with **NIST AI RMF**, **OWASP LLM Top-10**, and **HIPAA data-minimization** principles to help you review AI models responsibly.

---

## Features

- Interactive and command-line modes  
- Validated input with retries  
- Clear error messages and graceful exit  
- File saving with robust error handling  
- Ctrl+C interrupt support

---

## Installation

Clone the repository:

```
git clone <repository-url>
cd ai_terminal_prompt_main
```

(Optional) Create and activate a virtual environment:

```
python3 -m venv venv
source venv/bin/activate          # macOS/Linux
venv\Scripts\activate             # Windows
```

---

## Usage

Run interactively:

```
python ai_safety_prompt_generator.py
```

Run with arguments:

```
python ai_safety_prompt_generator.py --country US --context "Testing" --data_types "PII" --sharing "private" --risk_tolerance low
```

Make executable (macOS/Linux):

```
chmod +x ai_safety_prompt_generator.py
./ai_safety_prompt_generator.py
```

(Optional) Create an alias:

```
alias aisafety='python /path/to/ai_safety_prompt_generator.py'
aisafety
```

---

## Options

| Option           | Description                           | Default            |
|------------------|-------------------------------------|--------------------|
| `--country`      | Country or region                    | US                 |
| `--context`      | Prompt context                      | Healthcare chatbot  |
| `--data_types`   | Data types, e.g., PII, financial    | PII, PHI           |
| `--sharing`      | Sharing scope: private, internal, public | internal team   |
| `--risk_tolerance` | Risk tolerance: low, med, high      | low                |

Run without arguments for interactive mode. Use `--help` to see all options.

---

## Example Output

- Pre-check report on sensitive data and OWASP risks  
- Risk scoring table (Severity × Likelihood)  
- Redaction and rewrite recommendations  
- Five tailored safety controls  
- Final safe version with checklist

---

## File Structure

```
ai_terminal_prompt_main/
├── ai_safety_prompt_generator.py
├── requirements.txt
└── README.md
```

---

## Contributing

Contributions, issues, and feature requests are welcome. Please open an issue or submit a pull request.

---

## License

Specify your license here, e.g., MIT, Apache 2.0, etc.  
Include a `LICENSE` file in the project root.

---

## Contact

For support or inquiries, contact [stevenrhett].

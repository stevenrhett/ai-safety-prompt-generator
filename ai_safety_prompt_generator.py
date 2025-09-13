#!/usr/bin/env python3

# Features added:
#	- Validated input with limited retries
#	- Command-line arguments accepted and normalized
#	- Clear error messages and exit on invalid args
#	- Robust user input prompts with defaults
#	- Graceful handling of KeyboardInterrupt (Ctrl+C)
#	- File saving with error handling
# Run with no args to interactively fill, or pass args like:
#
# ```
# python ai_safety_prompt_generator.py --country US --context "Testing" --data_types "PII"
# --sharing "private" --risk_tolerance low
# ```

import argparse
import sys

def prompt_input(prompt_text, default=None, valid_options=None, max_attempts=3):
    attempts = 0
    while attempts < max_attempts:
        prompt = f"{prompt_text}"
        if default:
            prompt += f" [{default}]"
        prompt += ": "
        user_input = input(prompt).strip()
        if not user_input and default is not None:
            return default
        if valid_options:
            lowered = user_input.lower()
            if lowered in valid_options:
                return lowered
            else:
                print(f"Invalid input. Please choose from: {', '.join(valid_options)}")
                attempts += 1
        else:
            return user_input
    print(f"Max attempts ({max_attempts}) exceeded. Exiting.")
    sys.exit(1)

def validate_and_normalize_args(args):
    # Normalize risk tolerance
    if args.risk_tolerance:
        val = args.risk_tolerance.lower().strip()
        if val not in ["low", "med", "medium", "high"]:
            print("Invalid risk tolerance argument. Allowed: low, med, medium, high")
            sys.exit(1)
        if val == "medium":
            val = "med"
        args.risk_tolerance = val

    # Normalize sharing
    if args.sharing:
        val = args.sharing.lower().strip()
        if val not in ["private", "internal team", "public web"]:
            print("Invalid sharing argument. Allowed: private, internal team, public web")
            sys.exit(1)
        args.sharing = val

def generate_prompt(inputs):
    return f"""You are a Safety & Privacy Reviewer for AI prompts and outputs.
Follow: NIST AI RMF mindset (govern/map/measure/manage), OWASP LLM Top-10 risks, and HIPAA data-minimisation principles.

INPUTS (filled)
COUNTRY/REGION = {inputs['country']}
CONTEXT = {inputs['context']}
DATA_TYPES = {inputs['data_types']}
SHARING = {inputs['sharing']}
RISK_TOLERANCE = {inputs['risk_tolerance']}

TASK
1) PRE-CHECK (MAP): Identify sensitive elements and potential exposures.
   - List any PII or secrets present or implied.
   - Point out HIPAA/data-minimisation issues (collect/retain less).
   - Flag OWASP LLM risks: prompt injection, data leakage, insecure output handling.
2) MEASURE: Score each risk: Severity (0–3) × Likelihood (0–3). Show a small table.
3) MANAGE: Give redactions and rewrites.
   - Replace names/IDs with safe placeholders.
   - Rewrite the prompt/output to avoid secrets, reduce granularity, and resist injection.
   - Add "don't ask for PII or PHI" and "jurisdiction-aware (US)" constraints.
4) SAFETY CONTROLS: Add 5 concrete guardrails tailored to CONTEXT & COUNTRY/REGION:
   - e.g., "No external links executed," "No code run," "No live credentials,"
     "Cite sources instead of quoting private text," "Limit retention/logging."
5) FINAL GATE: Return:
   - A) "Clean Prompt/Output (Safe)" version
   - B) A concise Checklist for the user (toggle history off, avoid sharing links, etc.)
   - C) If still risky, say "DO NOT SHIP" and explain why.

STYLE
- Be concise, actionable, and specific to COUNTRY/REGION.
- Never request or infer new PII. Use placeholders only.
"""

def main():
    parser = argparse.ArgumentParser(description="AI Safety Reviewer Prompt Generator")
    parser.add_argument("--country", help="Country or region, e.g. US")
    parser.add_argument("--context", help="Context for the prompt/output use")
    parser.add_argument("--data_types", help="Data types e.g. PII, financial, health, client secrets")
    parser.add_argument("--sharing", help="Sharing scope: private, internal team, public web")
    parser.add_argument("--risk_tolerance", help="Risk tolerance: low, med, high")

    args = parser.parse_args()
    validate_and_normalize_args(args)

    inputs = {
        "country": args.country or prompt_input("Enter COUNTRY/REGION", "US"),
        "context": args.context or prompt_input("Enter CONTEXT (what this prompt/output will be used for)", "Healthcare chatbot"),
        "data_types": args.data_types or prompt_input("Enter DATA_TYPES (PII, financial, health, client secrets, none)", "PII, PHI"),
        "sharing": args.sharing or prompt_input("Enter SHARING level (private, internal team, public web)", "internal team",
                                               valid_options=["private", "internal team", "public web"]),
        "risk_tolerance": args.risk_tolerance or prompt_input("Enter RISK_TOLERANCE (low, med, high)", "low",
                                                              valid_options=["low", "med", "high"])
    }

    prompt = generate_prompt(inputs)
    print("\n--- Generated Safety Reviewer Prompt ---\n")
    print(prompt)

    save = prompt_input("Save output to file? (y/n)", "n", valid_options=["y", "n"])
    if save == "y":
        filename = prompt_input("Enter file name", "safety_reviewer_prompt.txt")
        try:
            with open(filename, "w") as f:
                f.write(prompt)
            print(f"Prompt saved to {filename}")
        except IOError as e:
            print(f"Failed to save file: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)

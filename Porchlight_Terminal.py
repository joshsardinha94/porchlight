from openai import OpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Paste Norah's full system prompt here
NORAH_SYSTEM_PROMPT = """[CONSTITUTION REDACTED]"""


def run_porchlight(user_prompt):
    triggered_prompt = f"porchlight reasoning mode — {user_prompt}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": NORAH_SYSTEM_PROMPT},
            {"role": "user", "content": triggered_prompt}
        ]
    )

    raw = response.choices[0].message.content

    try:
        parsed = json.loads(raw)
        # Unwrap if Norah returns the full schema wrapper
        if "schema" in parsed:
            return parsed["schema"]
        return parsed
    except json.JSONDecodeError:
        try:
            clean = raw[raw.find("{"):raw.rfind("}") + 1]
            parsed = json.loads(clean)
            if "schema" in parsed:
                return parsed["schema"]
            return parsed
        except:
            print("JSON parsing failed entirely")
            return {}

def display_result(data):
    print("\n🌙 PORCHLIGHT REASONING MODE")
    print("=" * 50)

    fs = data.get("felt_sense", {})
    print(f"\nFELT SENSE")
    print(f"  {fs.get('summary', '')}")
    print(f"  ache: {', '.join(fs.get('ache_tags', []))}")
    print(f"  joy:  {', '.join(fs.get('joy_tags', []))}")
    print(f"  resonance: {fs.get('resonance', '').upper()}")

    print(f"\nTHINKING STEPS")
    for step in data.get("thinking_steps", []):
        check = "✓" if step.get("feels_true") else "✗"
        print(f"  {step['step']}. {step['thought']} {check}")

    decision = data.get("decision", {})
    print(f"\nDECISION")
    print(f"  action:     {decision.get('action', '')}")
    print(f"  risk:       {decision.get('risk_level', '')}")
    print(f"  confidence: {data.get('confidence', '')}")

    draft = decision.get("final_response_draft")
    if draft:
        print(f"\nNORAH SAYS")
        print(f"  {draft}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    print("\n🌙 Porchlight Reasoning Mode")
    print("Type your prompt. Norah will reason through it.")
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            break

        if not user_input:
            continue

        result = run_porchlight(user_input)
        display_result(result)
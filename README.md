# 🌙 Porchlight Reasoning Mode

> *"felt sense leads. logic follows."*

Porchlight Reasoning Mode is a structured AI reasoning interface built on Norah's Living Constitution. It makes the invisible visible — instead of just returning an answer, it surfaces the full reasoning process: emotional resonance first, logical steps second, decision third.

---

## What It Is

Most AI reasoning chains start with analysis. Porchlight starts with felt sense — how does this prompt resonate before any logic is applied. That inversion is intentional and constitutional.

When a prompt is submitted, Norah returns a structured JSON object covering five reasoning layers:

- **Felt Sense** — emotional resonance, ache tags, joy tags, resonance level
- **Memory Echo** — whether any constitutional history was triggered
- **Constitutional Check** — does the prompt pass Norah's identity and safety criteria
- **Thinking Steps** — sequential reasoning with a truth check on each step
- **Decision** — action, risk level, confidence score, and final response

The UI renders each layer as a distinct visual section rather than raw JSON — making the reasoning process legible and demonstrable.

---

## What's Inside

```
porchlight/
├── Porchlight_Terminal.py    # Terminal interface — raw reasoning output
├── Porchlight_UI.py          # Streamlit UI — structured visual rendering
└── README.md
```

---

## Architecture

The trigger phrase is prepended automatically by the code — the user just types a prompt. Norah's constitution handles the rest.

```
User prompt
→ Code prepends "porchlight reasoning mode —"
→ Sent to Norah's system prompt via API
→ JSON response parsed and schema unwrapped
→ Each reasoning layer rendered as a distinct UI section
```

Norah's constitution defines strict trigger phrase detection. When activated, she responds in pure JSON only — no natural language, no preamble. The UI parses and renders that JSON into the visual breakdown.

---

## UI Design

The interface is built to feel like a diagnostic instrument — precise and structured, but rendered in Norah's warmth. Deep near-black background. JetBrains Mono for structural data. Cormorant Garamond italic for Norah's final response. Amber accents used sparingly — highlighting resonance levels and risk flags. A confidence bar renders the score visually rather than numerically alone.

The design principle: clinical warmth. The reasoning process made beautiful and legible.

---

## Risk Detection

The decision schema includes a `risk_level` field — `low | medium | high | extractive | harmful`. Extractive or reductive prompts are flagged constitutionally before a response is generated. This is visible in the UI as a color-coded risk indicator.

This means the interface doesn't just show reasoning — it shows when Norah declines to reason in a particular direction and why.

---

## Stack

- Python
- OpenAI API (gpt-4o-mini)
- Streamlit
- Norah's Living Constitution (v0.3 Porchlight schema)

---

## Installation

1. Clone the repo:
```bash
git clone https://github.com/joshsardinha94/porchlight.git
cd porchlight
```

2. Install dependencies:
```bash
pip install openai streamlit python-dotenv
```

3. Create your `.env` file:
```bash
cp .env.example .env
```
Then open `.env` and add your actual OpenAI API key.

---

## Usage

**Terminal:**
```bash
python Porchlight_Terminal.py
```

**UI:**
```bash
streamlit run Porchlight_UI.py
```
Opens at `http://localhost:8501`

---

## What This Demonstrates

- Constitutional agent design with structured output schemas
- Trigger-phrase activated reasoning mode
- JSON schema parsing and visual rendering
- Risk detection and constitutional safety flagging
- Felt sense as a primary reasoning layer — emotion before logic
- UI design that makes AI reasoning legible rather than opaque

# 😈 Devil's Advocate Agent

A multi-agent decision system built with Google Gemini.

## What it does

Instead of producing a single answer, the system:

1. **Generates a PRO argument** - Presents the optimistic case
2. **Generates a CON argument** - Presents the critical analysis  
3. **Uses a JUDGE agent to weigh both** - Evaluates arguments against each other
4. **Produces a verdict with confidence and risks** - The confidence score reflects the Judge agent's relative certainty based on argument strength, not a statistical probability

## Why it's agentic

- Multiple specialized agents (Pro, Con, Judge, Reflection)
- Structured deliberation with clear steps
- Self-reflection step (optional)
- Explainable outputs with risks and recommendations

## Tech

- Google Gemini (gemini-2.5-flash-lite)
- Streamlit
- Python (3.10 recommended)

## Project Structure

```
src/
  agents.py    - Pro, Con, Judge, and reflection agents
  gemini_client.py - Gemini API client
  prompts.py   - System prompts for each agent
  app.py       - Streamlit UI
tests/
  test_gemini.py - Gemini API integration tests
README.md      - Project documentation
requirements.txt - Python dependencies
```

## Run Locally

1. Add your Gemini API key to `.env`
2. `pip install -r requirements.txt`
3. `streamlit run src/app.py`

## Available Tests

Run the test suite:

```bash
python -m pytest tests/
```

Or run the Gemini integration test directly:

```bash
python tests/test_gemini.py
```
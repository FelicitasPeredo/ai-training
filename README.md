# ai-training

Repository for AI training experiments.

> Status: early setup. Language, framework and tooling are still to be decided.

## Requirements

- Git
- _To be defined (language / framework / hardware)_

## Installation

```bash
git clone https://github.com/FelicitasPeredo/ai-training.git
cd ai-training
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edit `.env` with your own values. **Never commit `.env`.**
_Dependency installation steps will be added once the stack is chosen._

## Usage

_To be defined when training starts._

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Project layout

```
configs/      placeholder configs (fictitious values only)
data/sample/  small synthetic samples only
tests/        pytest tests (e.g. .gitignore security rules)
```

## Security and data rules

- No `.env` files, API keys, tokens, passwords or credentials in the repo.
- No real user data or personal information; use synthetic samples only.
- Document required variables in `.env.example` with placeholder values.
- Shared configs use fictitious or test values.
- Optional secret scanning before commits: `pip install pre-commit && pre-commit install`.

# Agentic QA Framework Rules

## Python Environment
- ALWAYS execute Python commands using `.\.venv\Scripts\python.exe`.
- ALWAYS run tests using `.\.venv\Scripts\python.exe -m pytest`.
- ALWAYS install packages using `.\.venv\Scripts\python.exe -m pip`.
- Never call `pytest.exe` or `pip.exe` directly due to Windows Application Control policies.
- Never run global `python`, `pip`, or `pytest` commands.

## Coding Standards
- Use `httpx.AsyncClient` for all API calls and `pytest-asyncio` for async tests.
- Enforce strict response validation using Pydantic v2 `BaseModel` classes in `core/schemas.py`.
- Reuse shared fixtures from `tests/conftest.py` instead of duplicating setup logic.

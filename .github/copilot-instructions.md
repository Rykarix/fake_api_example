**NEVER** call `python ...` directly. **INSTEAD**, **ALWAYS** use `uv ...`
**NEVER** modify python dependencies via `pyproject.toml` directly. **INSTEAD**, **ALWAYS** use `uv add/remove ...`
**ALWAYS** adhere to DRY principals
**STRONGLY** adhere to SOLID principals but prioritise locality of behavior
**NEVER** run tests individually. **ALWAYS** run `just prep` to run the full test suite.
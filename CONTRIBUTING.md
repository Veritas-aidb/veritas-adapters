# Contributing to VERITAS Adapters

## How to Contribute

### Adding a New Adapter

1. Create a new directory under `src/veritas_adapters/your_db/`
2. Implement the `BaseAdapter` interface in `__init__.py`
3. Add optional dependencies to `pyproject.toml` under `[project.optional-dependencies]`
4. Write tests under `tests/test_your_db.py`
5. Update README.md with the new adapter information
6. Submit a Pull Request

### Improving Existing Adapters

- Add health check implementations
- Improve error handling and retry logic
- Add connection pooling support
- Write integration tests (requires Docker)

### Code Quality

- Run `ruff check .` for linting
- Run `mypy src/` for type checking
- Run `pytest` for tests
- Maintain 80%+ test coverage

### Commit Messages

Use conventional format: `type: description`
- `feat: add Neo4j adapter health check`
- `fix: handle connection timeout in PostgreSQL adapter`
- `test: add integration tests for Qdrant adapter`
- `docs: update adapter guide with Redis examples`

## Code of Conduct

See [CODE_OF_CONDUCT.md](https://github.com/Veritas-aidb/veritas-spec/blob/main/CODE_OF_CONDUCT.md).

## License

By contributing, you agree that your contributions will be licensed under Apache 2.0.

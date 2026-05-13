# Repository Notes

## Run
- Use the repo venv: `./.venv/Scripts/python.exe app.py` or activate `.venv` and run `flask run --debug`.
- Flask loads `.env` through `load_dotenv()` in `app.py`.

## Database
- PostgreSQL config is read from `.env`: `DB_USERNAME`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`.
- `.env` currently contains local credentials; do not commit or expose real credentials.
- `base_datos/_init_db(app)` builds the SQLAlchemy URI and runs `db.create_all()` at startup. There are no migrations.

## Architecture
- `app.py` is the Flask entrypoint and registers blueprints for clientes, canchas, and reservas.
- `base_datos/models.py` defines `Cliente`, `Cancha`, and `Reserva` SQLAlchemy models.
- Layering is `routes/` for HTTP, `services/` for validation/business rules, `repositories/` for DB access.
- Repositories currently expose module-level functions, not repository classes.

## Imports
- Keep package imports explicit when crossing folders, e.g. `from services import cliente_services` and `from repositories import cliente_repository`.
- Bare imports like `import cliente_services` or `import cancha_repository` can fail under `flask run` with `ModuleNotFoundError`.
- Empty `__init__.py` files in `routes/`, `services/`, `repositories/`, and `base_datos/` are intentional; they make those folders packages.

## API Prefixes
- Clientes: `/api/clientes/`
- Canchas: `/api/canchas/`
- Reservas: `/api/reservas/`

## Tooling
- No README, dependency manifest, test config, CI, or formatter config is present.
- Code contains `# pyrefly: ignore` comments, but no pyrefly config or command is present in the repo.

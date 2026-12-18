# Build REST API

A small FastAPI service for managing items. The data store is in-memory and is
reset whenever the application process restarts.

## Install

Install the project and its test tools in an isolated environment:

```sh
python -m pip install -e '.[dev]'
```

## Run

Start the development server from the repository root:

```sh
uvicorn build_rest_api.main:app --app-dir src --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive documentation is
at `/docs`; the health endpoint is `/health`.

## Endpoints

- `GET /health` — service health
- `POST /items` — create an item (`name`, optional `description`, `price`)
- `GET /items` — list items
- `GET /items/{item_id}` — retrieve one item
- `PUT /items/{item_id}` — replace an item
- `DELETE /items/{item_id}` — delete an item

## Test

```sh
pytest
```
# build_rest_api

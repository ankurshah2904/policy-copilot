# Architecture Decisions

## 1. Strict Pydantic Schemas at the API Boundary
* **Decision:** Validate all incoming requests and outgoing responses with Pydantic models (`PolicyQuestion`, `PolicyAnswer`) and return HTTP `422` on invalid input.
* **Why:** Prevents "soft failures" (`200 OK` with an error string), catches bad payloads before downstream compute/LLM calls run, and lets monitoring tools distinguish client errors (`4xx`) from server crashes (`5xx`).

## 2. Fail-Fast Configuration via `pydantic-settings`
* **Decision:** Load environment config through a typed `Settings` class with `Literal["local", "staging", "prod"]`.
* **Why:** Forces misconfigured deployments to fail immediately at startup rather than silently misbehaving mid-request.

## 3. Docker Build Hygiene & Layer Caching
* **Decision:** Exclude `.env` via `.dockerignore`, and copy `pyproject.toml`/`uv.lock` + run `uv sync` before copying `app/`.
* **Why:** Prevents secrets from being baked into immutable image layers (config is injected at runtime instead), and caches installed dependencies so code-only edits rebuild in seconds.

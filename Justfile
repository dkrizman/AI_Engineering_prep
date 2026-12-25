build:
    docker compose build

up:
    docker compose up -d

dev:
    docker compose up

down:
    docker compose down

logs:
    docker compose logs -f app

test:
    uv run pytest
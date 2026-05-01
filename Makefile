.PHONY: dev prod down logs ps

dev:
	docker compose --profile dev up --build

prod:
	docker compose --profile prod up --build -d

down:
	docker compose --profile dev --profile prod down

logs:
	docker compose --profile dev --profile prod logs -f

ps:
	docker compose ps

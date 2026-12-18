@'

\# Flask app behind an Nginx reverse proxy



A Flask app served by gunicorn, with Nginx as a reverse proxy. Docker Compose runs both services, with a health check and a restart policy.



\## Run it

&#x20;   docker compose up -d --build

&#x20;   docker compose ps



Open http://localhost:8081 once `app` shows healthy.



\## Skills practiced

Dockerfile, Docker Compose, reverse proxy, health checks, logs.

'@ | Set-Content README.md


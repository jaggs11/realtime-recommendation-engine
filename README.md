# Real-Time E-Commerce Recommendation Engine

A real-time recommendation pipeline built with Kafka, Spark, MongoDB, Flask, and a simple HTML/JS frontend — all orchestrated with Docker Compose.

## Architecture

```
Producer  →  Kafka  →  Recommendation Engine  →  MongoDB  →  Flask API  →  Frontend
```

- **Producer** — generates synthetic e-commerce events (view / click / cart / purchase) and publishes them to Kafka.
- **Kafka + Zookeeper** — event streaming backbone.
- **Spark container** — runs the recommendation engine, which consumes events and updates per-user scores in MongoDB.
- **MongoDB** — stores recommendation scores keyed by `(user_id, product_id)`.
- **Flask API** — exposes recommendations over HTTP on port `5000`.
- **Frontend** — static HTML/CSS/JS that fetches recommendations from the API.

## Scoring weights

| Action   | Score |
|----------|-------|
| view     | 1     |
| click    | 2     |
| cart     | 3     |
| purchase | 5     |

## Prerequisites

- Docker Desktop (with Docker Compose v2)
- ~4 GB free RAM for the containers

## Running the project

### 1. Start Docker Desktop
Wait until it says **Docker Engine running**.

### 2. Start all services
From the project root:
```bash
docker compose up -d
```

This starts: `producer`, `kafka`, `zookeeper`, `spark`, `mongodb`, `api`.

### 3. Confirm containers are up
```bash
docker ps
```

### 4. Start the recommendation engine
```bash
docker exec -it spark bash
# inside the container:
pip install kafka-python pymongo
python3 /app/recommendation_engine.py
```

Leave this running. You should see lines like:
```
Processing: {'user_id': 101, 'product_id': 3, 'action': 'view'}
```

### 5. Watch live events (optional)
In another terminal:
```bash
docker logs -f producer
```

### 6. Inspect MongoDB
```bash
docker exec -it mongodb mongosh
use recommender
db.recommendations.find()
```

### 7. Open the frontend
Open `frontend/index.html` in a browser and enter a user ID (e.g. `101`).

## Project structure

```
├── api/                    # Flask API
│   └── app.py
├── producer/               # Kafka event producer
│   └── event_generator.py
├── spark_app/              # Recommendation engine consumer
│   └── recommendation_engine.py
├── frontend/               # Static HTML/CSS/JS UI
│   ├── index.html
│   ├── script.js
│   └── styles.css
├── data/
│   └── products.csv        # Product catalog
└── docker-compose.yml
```

## Stopping and cleaning up

```bash
# stop containers
docker compose down

# stop and remove volumes too
docker compose down -v
```

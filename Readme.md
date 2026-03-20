# 🚀 CDC Pipeline: PostgreSQL → Meilisearch → Live UI

## 📌 Overview
This project implements a real-time Change Data Capture (CDC) pipeline that streams database changes from PostgreSQL to a search engine (Meilisearch) and displays live updates in a frontend UI.

---

## 🧠 Architecture

PostgreSQL → CDC Consumer → Meilisearch → API (SSE) → Frontend UI

---

## ⚙️ Tech Stack

- PostgreSQL (Logical Replication enabled)
- Python (CDC Consumer)
- Meilisearch (Search Engine)
- Flask (API + SSE)
- HTML + JavaScript (Frontend)
- Docker (Containerization)

---

## 🔥 Features

- Real-time data sync from DB to search index
- Full-text search using Meilisearch
- Live CDC event feed using Server-Sent Events
- Docker-based multi-service setup
- Event-driven architecture

---

## 🧩 Services

| Service | Description |
|--------|------------|
| postgres | Source database |
| cdc-consumer | Reads DB changes |
| meilisearch | Search engine |
| api | SSE + event streaming |
| frontend | UI for search + live feed |

---

## ▶️ How to Run

```bash
docker compose up --build

🧪 Test Steps

Insert data into PostgreSQL:

INSERT INTO products (name, description, price)
VALUES ('Laptop','Gaming laptop',99999);

Search in UI → see result

Check live feed → see update instantly

📡 API Endpoints

/api/cdc-stream → Live CDC events (SSE)

/push-event → Internal event ingestion

🎯 Key Concepts

Change Data Capture (CDC)

WAL (Write-Ahead Log)

Event-driven systems

Real-time data pipelines
# RAG App with Gemini + Caching

## Setup

### 1. Backend
cd backend
pip install -r ../requirements.txt

python manage.py makemigrations
python manage.py migrate

pip install sentence-transformers

### 2. Load Data
python manage.py load_data

### 3. Run Server
python manage.py runserver

### 4. Start Redis
redis-server

### 5. UI
cd ui
streamlit run app.py

---

## Features

- RAG Pipeline
- KV Cache (Redis)
- Semantic Cache (Vector similarity)
- Metrics API

---

## API

POST /api/ask  
GET /api/metrics

---

## Demo Flow

1. Ask question → slow
2. Ask again → fast (KV cache)
3. Similar question → semantic cache
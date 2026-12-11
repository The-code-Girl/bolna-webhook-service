
## Setup and Installation

### Option 1: Run using Docker (Recommended)

Requirements:
- Docker
- Docker Compose

Start the application and PostgreSQL with:

```bash
docker compose up --build
```

The API runs at:

http://localhost:8000

Interactive API documentation:

http://localhost:8000/docs

Health check:

http://localhost:8000/health

To stop the application:

```bash
docker compose down
```

### Option 2: Run locally

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure PostgreSQL in `.env`:

```env
DATABASE_URL=postgresql+psycopg2://bolna_user:your_password@localhost:5432/bolna_db
```

4. Create the PostgreSQL database and user matching your configuration.

5. Start the server:

```bash
uvicorn app.main:app --reload
```

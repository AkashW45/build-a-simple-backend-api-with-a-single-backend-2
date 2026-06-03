# Inspirational Quotes API

A simple FastAPI service that returns a random inspirational quote from a hardcoded list.

## Quick Start

### Using Python directly

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   uvicorn main:app --reload
   ```
4. Open [http://localhost:8000/quote](http://localhost:8000/quote) to get a quote.
5. Interactive docs at [http://localhost:8000/docs](http://localhost:8000/docs).

### Using Docker

```bash
docker build -t quotes-api .
docker run -p 8000:8000 quotes-api
```

## Testing

```bash
pytest
```

## Endpoints

- `GET /quote` – returns `{"quote": "..."}` with a random inspirational message.

## License

MIT

from fastapi import FastAPI
from quotes import get_random_quote

app = FastAPI(
    title="Inspirational Quotes API",
    description="Returns a random inspirational quote from a curated list.",
    version="1.0.0",
)


@app.get("/quote", summary="Get a random inspirational quote")
def read_random_quote():
    """
    Returns a random inspirational quote in JSON format.
    """
    quote = get_random_quote()
    return {"quote": quote}

import random
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Inspirational Quotes API",
    description="Returns a random inspirational quote from a curated list.",
    version="1.0.0",
)


@app.get("/quote", summary="Get a random inspirational quote")
def read_random_quote():
    """
    Returns a random inspirational quote from an internal curated list.
    Each call returns a different quote (random selection).
    """
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "In the middle of difficulty lies opportunity. - Albert Einstein",
        "Believe you can and you're halfway there. - Theodore Roosevelt",
        "It does not matter how slowly you go as long as you do not stop. - Confucius",
        "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill",
        "The best time to plant a tree was 20 years ago. The second best time is now. - Chinese Proverb",
        "Your limitation—it's only your imagination.",
        "Push yourself, because no one else is going to do it for you.",
        "Great things never come from comfort zones.",
        "Dream it. Wish it. Do it.",
    ]
    quote = random.choice(quotes)
    return {"quote": quote}


@app.get("/health", summary="Health check")
def health():
    """
    Returns a JSON health status.
    """
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse, summary="Web UI for quotes")
def home():
    """
    Returns a styled HTML page that displays a quote and has a 'New Quote' button
    that fetches a new quote from the /quote endpoint without reloading.
    """
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inspirational Quotes</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 16px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            padding: 40px;
            max-width: 600px;
            text-align: center;
        }
        #quote-text {
            font-size: 1.8em;
            color: #333;
            margin-bottom: 30px;
            line-height: 1.4;
        }
        button {
            background: #667eea;
            color: white;
            border: none;
            padding: 14px 36px;
            font-size: 1.1em;
            border-radius: 8px;
            cursor: pointer;
            transition: background 0.3s ease;
        }
        button:hover {
            background: #5a67d8;
        }
    </style>
</head>
<body>
    <div class="container">
        <div id="quote-text">Click "New Quote" to get inspired!</div>
        <button id="new-quote-btn">New Quote</button>
    </div>
    <script>
        document.getElementById('new-quote-btn').addEventListener('click', function() {
            fetch('/quote')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('quote-text').innerText = data.quote;
                })
                .catch(error => console.error('Error:', error));
        });
    </script>
</body>
</html>"""
    return HTMLResponse(content=html_content)
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inspirational Quotes</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            padding: 20px;
            box-sizing: border-box;
        }
        .container {
            background: white;
            border-radius: 16px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            padding: 40px;
            max-width: 600px;
            width: 100%;
            text-align: center;
        }
        h1 {
            color: #333;
            margin-top: 0;
            font-size: 24px;
        }
        .quote {
            font-size: 28px;
            line-height: 1.5;
            margin: 30px 0;
            color: #555;
            font-style: italic;
            min-height: 80px;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            background: #f9f9f9;
            border-radius: 8px;
        }
        button {
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 30px;
            font-size: 16px;
            border-radius: 8px;
            cursor: pointer;
            transition: background 0.3s;
            font-weight: bold;
        }
        button:hover {
            background: #5a67d8;
        }
        button:disabled {
            background: #aaa;
            cursor: not-allowed;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>✨ Inspiration ✨</h1>
        <div id="quote" class="quote">Click the button to get inspired!</div>
        <button id="new-quote-btn">New Quote</button>
    </div>
    <script>
        const quoteElement = document.getElementById('quote');
        const button = document.getElementById('new-quote-btn');

        async function fetchQuote() {
            button.disabled = true;
            button.textContent = 'Loading...';
            try {
                const response = await fetch('/quote');
                const data = await response.json();
                quoteElement.textContent = data.quote;
            } catch (error) {
                quoteElement.textContent = 'Failed to fetch quote. Try again.';
            } finally {
                button.disabled = false;
                button.textContent = 'New Quote';
            }
        }

        button.addEventListener('click', fetchQuote);
        // Load a quote on page load
        window.addEventListener('DOMContentLoaded', fetchQuote);
    </script>
</body>
</html>"""
    return HTMLResponse(content=html_content, status_code=200)

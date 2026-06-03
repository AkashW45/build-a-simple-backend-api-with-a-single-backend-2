import random
from flask import Flask, jsonify

app = Flask(__name__)

QUOTES = [
    "The best way to predict the future is to create it. - Peter Drucker",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "It does not matter how slowly you go as long as you do not stop. - Confucius",
    "The only impossible journey is the one you never begin. - Tony Robbins",
    "In the middle of every difficulty lies opportunity. - Albert Einstein",
    "Your limitation—it's only your imagination. - Unknown",
    "Push yourself, because no one else is going to do it for you. - Unknown",
]


def get_random_quote() -> str:
    """Return a randomly selected quote from the hardcoded list."""
    return random.choice(QUOTES)


@app.route('/')
def home():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Quote of the Moment</title>
        <style>
            body {
                font-family: 'Georgia', serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
                color: #fff;
            }
            .container {
                text-align: center;
                background: rgba(255,255,255,0.15);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                padding: 40px;
                max-width: 700px;
                box-shadow: 0 8px 32px 0 rgba(0,0,0,0.3);
            }
            #quote {
                font-size: 1.8rem;
                line-height: 1.4;
                margin: 30px 0;
                min-height: 4em;
                transition: opacity 0.3s ease;
            }
            button {
                background: #fff;
                color: #667eea;
                border: none;
                padding: 12px 30px;
                font-size: 1.1rem;
                border-radius: 50px;
                cursor: pointer;
                font-weight: bold;
                transition: transform 0.2s, box-shadow 0.2s;
                box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            }
            button:hover {
                transform: scale(1.05);
                box-shadow: 0 6px 20px rgba(0,0,0,0.3);
            }
            button:active {
                transform: scale(0.95);
            }
            .title {
                font-size: 2.5rem;
                margin-bottom: 10px;
                font-weight: 300;
                letter-spacing: 1px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="title">✨ Quote Generator</div>
            <div id="quote">Loading...</div>
            <button id="new-quote-btn">New Quote</button>
        </div>
        <script>
            async function fetchQuote() {
                try {
                    const response = await fetch('/quote');
                    const data = await response.json();
                    document.getElementById('quote').textContent = data.quote;
                } catch (error) {
                    document.getElementById('quote').textContent = 'Failed to load quote.';
                }
            }
            document.getElementById('new-quote-btn').addEventListener('click', fetchQuote);
            // Load first quote on page load
            fetchQuote();
        </script>
    </body>
    </html>
    """
    return html_content, 200, {'Content-Type': 'text/html'}


@app.route('/quote')
def quote():
    return jsonify({"quote": get_random_quote()})


@app.route('/health')
def health():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(debug=True)

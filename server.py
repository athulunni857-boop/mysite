from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    files = os.listdir('.')
    cards = ""

    for f in files:
        if f == "server.py":
            continue
        cards += f'''
        <div class="card">
            <h3>{f}</h3>
            <a href="/files/{f}" class="btn">Download</a>
        </div>
        '''

    return f'''
    <html>
    <head>
    <style>
    body {{
        background: #0f172a;
        color: white;
        font-family: Arial;
        text-align: center;
    }}
    h1 {{
        margin-top: 20px;
    }}
    .container {{
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
    }}
    .card {{
        background: #1e293b;
        padding: 20px;
        margin: 10px;
        border-radius: 10px;
        width: 200px;
        box-shadow: 0 0 10px rgba(0,0,0,0.5);
    }}
    .btn {{
        display: inline-block;
        padding: 10px;
        background: #22c55e;
        color: white;
        text-decoration: none;
        border-radius: 5px;
    }}
    .btn:hover {{
        background: #16a34a;
    }}
    </style>
    </head>

    <body>
    <h1>📥 My Download Store</h1>
    <div class="container">
    {cards}
    </div>
    </body>
    </html>
    '''

@app.route('/files/<name>')
def files(name):
    return send_from_directory('.', name)

import os
port = int(os.environ.get("PORT", 8000))
app.run(host='0.0.0.0', port=port)

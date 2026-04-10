from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    files = os.listdir('.')
    links = ""

    for f in files:
        if f == "server.py":
            continue
        links += f'<li>📄 {f} - <a href="/files/{f}">Download</a></li>'

    return f'''
    <html>
    <body style="background:black; color:white; font-family:Arial;">
    <h2>📥 Download Center</h2>
    <ul>
    {links}
    </ul>
    </body>
    </html>
    '''

@app.route('/files/<name>')
def files(name):
    return send_from_directory('.', name)

import os
port = int(os.environ.get("PORT", 5000))
app.run(host='0.0.0.0', port=port)

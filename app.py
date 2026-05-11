from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        html = """
<!DOCTYPE html>
<html>
<head>
    <title>My Docker App</title>
    <style>
        body {
            background-color: #1e1e2e;
            color: white;
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .card {
            background: #313244;
            padding: 40px;
            border-radius: 16px;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        }
        h1 { color: #cba6f7; }
        p  { color: #cdd6f4; }
        .badge {
            background: #cba6f7;
            color: #1e1e2e;
            padding: 6px 16px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>🐳 Hello from the Space</h1>
        <p>This page is running inside a Docker container</p>
        <p>Built by <strong>Ash</strong></p>
        <br>
        <span class="badge">Ash × Docker</span>
    </div>
</body>
</html>
        """
        self.wfile.write(html.encode())

HTTPServer(("", 8000), Handler).serve_forever()

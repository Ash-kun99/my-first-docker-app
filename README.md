# My First Docker App 🐳

A simple Python web server running inside a Docker container.

## Built With
- Python 3.11
- Docker
- Zorin OS

## How to Run
```bash
docker build -t my-first-app .
docker run -d -p 8000:8000 my-first-app
```
Then open http://localhost:8000

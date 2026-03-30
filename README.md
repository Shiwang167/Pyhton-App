# Docker Python App

A simple Flask web application ready to run in Docker.

## Quick Start

### Local Development
```bash
pip install -r requirements.txt
python app1.py
```
Visit: `http://localhost:5000`

### Docker Build & Run
```bash
# Build the image
docker build -t my-python-app .

# Run the container
docker run -p 5000:5000 my-python-app
```
Visit: `http://localhost:5000`

## Files
- `app1.py` - Flask application main file
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker configuration
- `.gitignore` - Git ignore rules

## API Endpoints
- `GET /` - Home page (HTML)
- `GET /api/hello` - JSON API response

## Environment Variables
- `ENVIRONMENT` - Set to 'development' or 'production' (default: production in Docker)

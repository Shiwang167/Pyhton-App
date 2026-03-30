from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker App</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                display: flex; 
                justify-content: center; 
                align-items: center; 
                height: 100vh; 
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                text-align: center;
                background: white;
                padding: 50px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            }
            h1 { color: #333; margin: 0; }
            p { color: #666; margin-top: 10px; }
            .status { color: #28a745; font-weight: bold; font-size: 18px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐳 Docker Container Running!</h1>
            <p>Your Python Flask app is working perfectly in Docker</p>
            <p class="status">✓ Status: Active</p>
        </div>
    </body>
    </html>
    '''

@app.route('/api/hello')
def api_hello():
    return {
        'message': 'Hello from Docker Container!',
        'status': 'running',
        'environment': os.getenv('ENVIRONMENT', 'development')
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

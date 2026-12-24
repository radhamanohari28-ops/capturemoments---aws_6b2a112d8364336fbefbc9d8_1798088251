# Gunicorn configuration template for Flask module app.py with app = Flask(...)
bind = "127.0.0.1:5000"
workers = 2
timeout = 120
accesslog = "-"
errorlog = "-"

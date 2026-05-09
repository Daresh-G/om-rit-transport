import sys
import os
from app import create_app

# Expose app at module level for WSGI servers like Gunicorn
app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)

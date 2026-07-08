import sys
import os

# Add current directory to PYTHONPATH so that 'src' is recognized
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.frameworks.web.flask_app import create_app

app = create_app()

if __name__ == "__main__":
    print("--- Starting Web API ---")
    app.run(debug=True, port=5000)

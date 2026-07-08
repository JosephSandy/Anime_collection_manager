import sys
import argparse
from src.frameworks.web.flask_app import create_app
from src.frameworks.cli.cli_app import run_cli

def main():
    parser = argparse.ArgumentParser(description="Anime Collection Manager")
    parser.add_argument(
        "--mode", 
        choices=["web", "cli"], 
        default="cli", 
        help="Select the interface mode: 'web' for API or 'cli' for interactive terminal."
    )
    
    args = parser.parse_args()

    if args.mode == "web":
        print("--- Starting Web API ---")
        app = create_app()
        app.run(debug=True, port=5000)
    else:
        run_cli()

if __name__ == "__main__":
    main()
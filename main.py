import argparse
import sys
import os

# Add current directory to PYTHONPATH so that 'src' is recognized
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from src.frameworks.cli.cli_app import run_cli

def main():
    parser = argparse.ArgumentParser(description="Anime Collection Manager")
    parser.add_argument(
        "--mode", 
        choices=["web", "cli"], 
        default="cli", 
        help="Choose interface mode: 'web' for REST API or 'cli' for terminal."
    )
    
    args = parser.parse_args()

    if args.mode == "web":
        print("--- Starting Web API ---")
       
    else:
        print("==========================================================================\n Your journey into the world of anime is being prepared, MASTER...\n==========================================================================")
        run_cli()

if __name__ == "__main__":
    main()
import os
import subprocess
import sys

def run_streamlit():
    app_path = os.path.join(os.path.dirname(__file__), "ui.py")
    subprocess.run(["streamlit", "run", app_path])

if __name__ == "__main__":
    try:
        run_streamlit()
    except KeyboardInterrupt:
        print("\nStopping application...")
        sys.exit(0)

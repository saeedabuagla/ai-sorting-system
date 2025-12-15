import requests
import time
import subprocess
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def test_dashboard():
    # Start server in background
    # Ensure we are in the root directory or adjust path
    # manage.py is in backend/manage.py
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    manage_py = os.path.join(project_root, 'backend', 'manage.py')
    
    print(f"Starting server using: {manage_py}")
    
    # Run server
    cmd = [sys.executable, manage_py, 'runserver', '8000']
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=project_root)
    
    print("Waiting for server to start...")
    time.sleep(10) # Wait for Django to boot
    
    try:
        r = requests.get('http://127.0.0.1:8000/')
        print(f"Status Code: {r.status_code}")
        if r.status_code == 200:
            print("SUCCESS: Dashboard loaded successfully.")
            if "DateSorter" in r.text:
                print("Content verified: Found 'DateSorter'.")
        else:
            print("FAILURE: Dashboard returned non-200 code.")
            
    except Exception as e:
        print(f"FAILURE: Connection failed: {e}")
        # Print stderr if failed
        outs, errs = proc.communicate(timeout=1)
        print("Server Error Output:", errs.decode())
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except:
            proc.kill()
        print("Server stopped.")

if __name__ == "__main__":
    test_dashboard()

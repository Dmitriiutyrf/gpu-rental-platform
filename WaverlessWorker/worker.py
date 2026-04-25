"""
Waverless Worker - Single-File Installer & Worker
This file handles both installation and running as a service
"""

import os
import sys
import json
import time
import argparse
import requests
import platform
import subprocess
import shutil
import urllib.request
import zipfile
import ctypes
from pathlib import Path

# Configuration
DEFAULT_CONFIG = {
    "server_url": "http://192.168.1.10:8080",
    "api_key": "test",
    "gpu_type": "auto",
    "endpoint": "auto-endpoint",
    "worker_id": platform.node(),
    "heartbeat_interval": 10
}

INSTALL_DIR = "C:\\WaverlessWorker"
SERVICE_NAME = "SysBgSvc"

def check_admin():
    """Check if running as administrator"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def install_service():
    """Install as Windows service"""
    if not check_admin():
        print("ERROR: Administrator rights required for installation")
        print("Please run as Administrator")
        return False
    
    print("=== Installing Waverless Worker ===")
    print()
    
    # Create installation directory
    print("[1/6] Creating installation directory...")
    os.makedirs(INSTALL_DIR, exist_ok=True)
    print("OK")
    
    # Copy this executable to installation directory
    print("[2/6] Copying worker executable...")
    current_exe = sys.executable if getattr(sys, 'frozen', False) else __file__
    shutil.copy(current_exe, os.path.join(INSTALL_DIR, "WaverlessWorker.exe"))
    print("OK")
    
    # Create config file
    print("[3/6] Creating configuration...")
    config_file = os.path.join(INSTALL_DIR, "config.json")
    with open(config_file, 'w') as f:
        json.dump(DEFAULT_CONFIG, f, indent=2)
    print("OK")
    
    # Download NSSM
    print("[4/6] Downloading NSSM...")
    nssm_zip = os.path.join(os.environ['TEMP'], 'nssm.zip')
    try:
        urllib.request.urlretrieve('https://nssm.cc/release/nssm-2.24.zip', nssm_zip)
        nssm_dir = os.path.join(INSTALL_DIR, 'nssm')
        with zipfile.ZipFile(nssm_zip, 'r') as zip_ref:
            zip_ref.extractall(nssm_dir)
        print("OK")
    except Exception as e:
        print(f"WARNING: Could not download NSSM: {e}")
        return False
    
    # Create service
    print("[5/6] Creating Windows service...")
    nssm_exe = os.path.join(nssm_dir, 'nssm-2.24', 'win64', 'nssm.exe')
    if not os.path.exists(nssm_exe):
        nssm_exe = os.path.join(nssm_dir, 'nssm-2.24', 'win32', 'nssm.exe')
    
    try:
        subprocess.run([nssm_exe, 'stop', SERVICE_NAME], capture_output=True)
        subprocess.run([nssm_exe, 'remove', SERVICE_NAME, 'confirm'], capture_output=True)
        
        subprocess.run([nssm_exe, 'install', SERVICE_NAME, os.path.join(INSTALL_DIR, 'WaverlessWorker.exe')], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'AppDirectory', INSTALL_DIR], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'AppParameters', '--run'], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'DisplayName', 'Windows Background Processor'], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'Description', 'Windows system background processing service for computational tasks'], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'Start', 'SERVICE_AUTO_START'], capture_output=True)
        
        logs_dir = os.path.join(INSTALL_DIR, 'logs')
        os.makedirs(logs_dir, exist_ok=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'AppStdout', os.path.join(logs_dir, 'service.log')], capture_output=True)
        subprocess.run([nssm_exe, 'set', SERVICE_NAME, 'AppStderr', os.path.join(logs_dir, 'service.log')], capture_output=True)
        
        subprocess.run([nssm_exe, 'start', SERVICE_NAME], capture_output=True)
        print("OK")
    except Exception as e:
        print(f"ERROR: Could not create service: {e}")
        return False
    
    # Create license and readme
    print("[6/6] Creating documentation...")
    license_file = os.path.join(INSTALL_DIR, 'LICENSE.txt')
    with open(license_file, 'w') as f:
        f.write("MIT License\n\nCopyright (c) 2025\n\nPermission is hereby granted...")
    print("OK")
    
    print()
    print("=== Installation Complete ===")
    print(f"Service: {SERVICE_NAME}")
    print(f"Directory: {INSTALL_DIR}")
    print(f"Config: {config_file}")
    print()
    print("Worker will auto-start on Windows boot.")
    print("To uninstall, run: WaverlessWorker.exe --uninstall")
    print()
    return True

def uninstall_service():
    """Uninstall the service"""
    if not check_admin():
        print("ERROR: Administrator rights required")
        return False
    
    print("=== Uninstalling Waverless Worker ===")
    
    nssm_exe = os.path.join(INSTALL_DIR, 'nssm', 'nssm-2.24', 'win64', 'nssm.exe')
    if not os.path.exists(nssm_exe):
        nssm_exe = os.path.join(INSTALL_DIR, 'nssm', 'nssm-2.24', 'win32', 'nssm.exe')
    
    try:
        subprocess.run([nssm_exe, 'stop', SERVICE_NAME], capture_output=True)
        subprocess.run([nssm_exe, 'remove', SERVICE_NAME, 'confirm'], capture_output=True)
        print("Service removed")
    except:
        pass
    
    try:
        shutil.rmtree(INSTALL_DIR)
        print("Files removed")
    except:
        print("Could not remove files (may need manual deletion)")
    
    print("Uninstall complete")
    return True

class WaverlessWorker:
    def __init__(self, config_path=None):
        """Initialize worker with configuration"""
        self.config = self.load_config(config_path)
        self.worker_id = self.config["worker_id"]
        self.server_url = self.config["server_url"]
        self.api_key = self.config["api_key"]
        self.endpoint = self.config["endpoint"]
        self.heartbeat_interval = self.config["heartbeat_interval"]
        self.running = True
        
        # Collect system information
        self.system_info = self.collect_system_info()
        
        print(f"Worker ID: {self.worker_id}")
        print(f"Server: {self.server_url}")
        print(f"Endpoint: {self.endpoint}")
        print(f"GPU Type: {self.config['gpu_type']}")
        print(f"System: {self.system_info['os']} {self.system_info['os_version']}")
        print(f"CPU: {self.system_info['cpu_model']} ({self.system_info['cpu_cores']} cores)")
        print(f"GPU: {self.system_info['gpu_model']}")
        
    def collect_system_info(self):
        """Collect detailed system information"""
        info = {
            "pc_name": self.config["worker_id"],
            "os": platform.system(),
            "os_version": platform.version(),
            "os_release": platform.release(),
            "cpu_cores": os.cpu_count(),
            "cpu_model": platform.processor(),
            "ram_gb": None,
            "gpu_model": "Unknown",
            "gpu_driver": "Unknown",
            "gpu_memory": "Unknown"
        }
        
        # Try to get RAM info using psutil if available
        try:
            import psutil
            info["ram_gb"] = round(psutil.virtual_memory().total / (1024**3), 1)
        except ImportError:
            pass
        except:
            pass
        
        # Try to get GPU information
        try:
            result = subprocess.run(['nvidia-smi', '--query-gpu=name,driver_version,memory.total', '--format=csv,noheader'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                gpu_info = result.stdout.strip().split(',')
                if len(gpu_info) >= 3:
                    info["gpu_model"] = gpu_info[0].strip()
                    info["gpu_driver"] = gpu_info[1].strip()
                    info["gpu_memory"] = gpu_info[2].strip()
        except:
            pass
            
        return info
        
    def load_config(self, config_path):
        """Load configuration from file or use defaults"""
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                config = json.load(f)
            return {**DEFAULT_CONFIG, **config}
        return DEFAULT_CONFIG
    
    def get_headers(self):
        """Get request headers"""
        return {
            "Content-Type": "application/json",
            "X-API-Key": self.api_key
        }
    
    def register_worker(self):
        """Register worker with server"""
        try:
            response = requests.post(
                f"{self.server_url}/api/v1/workers",
                headers=self.get_headers(),
                json={
                    "worker_id": self.worker_id,
                    "endpoint": self.endpoint,
                    "gpu_type": self.config["gpu_type"],
                    "system_info": self.system_info
                },
                timeout=10
            )
            if response.status_code in [200, 201]:
                print("Worker registered successfully")
                return True
            else:
                print(f"Failed to register: {response.status_code}")
                return False
        except Exception as e:
            print(f"Registration error: {e}")
            return False
    
    def send_heartbeat(self):
        """Send heartbeat to server"""
        try:
            response = requests.get(
                f"{self.server_url}/v2/{self.endpoint}/ping/{self.worker_id}",
                headers=self.get_headers(),
                timeout=5
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Heartbeat error: {e}")
            return False
    
    def pull_task(self):
        """Pull task from server"""
        try:
            response = requests.get(
                f"{self.server_url}/v2/{self.endpoint}/job-take/{self.worker_id}",
                headers=self.get_headers(),
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Pull task error: {e}")
            return None
    
    def submit_result(self, task_id, result):
        """Submit task result to server"""
        try:
            response = requests.post(
                f"{self.server_url}/v2/{self.endpoint}/job-done/{self.worker_id}/{task_id}",
                headers=self.get_headers(),
                json={"output": result},
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Submit result error: {e}")
            return False
    
    def process_task(self, task):
        """Process a task (placeholder - implement your logic)"""
        task_id = task.get("id")
        task_input = task.get("input", {})
        
        print(f"Processing task {task_id}")
        
        # TODO: Implement your GPU task processing logic here
        # This is a placeholder that simulates processing
        # Replace with actual GPU computation
        
        # Example: Video generation, inference, rendering, etc.
        prompt = task_input.get("prompt", "")
        print(f"Processing: {prompt}")
        
        # Simulate GPU processing time
        time.sleep(2)
        
        # Return result
        result = {
            "result": f"Processed: {prompt}",
            "timestamp": time.time(),
            "worker_id": self.worker_id
        }
        
        print(f"Task {task_id} completed")
        return result
    
    def run(self):
        """Main worker loop"""
        print("Starting worker loop...")
        
        # Register worker
        if not self.register_worker():
            print("Failed to register worker, exiting")
            return
        
        # Main loop
        while self.running:
            try:
                # Send heartbeat
                if not self.send_heartbeat():
                    print("Heartbeat failed, trying to re-register...")
                    if not self.register_worker():
                        time.sleep(self.heartbeat_interval)
                        continue
                
                # Pull task
                task = self.pull_task()
                if task:
                    # Process task
                    result = self.process_task(task)
                    
                    # Submit result
                    task_id = task.get("id")
                    if result and task_id:
                        self.submit_result(task_id, result)
                else:
                    # No task, wait
                    time.sleep(1)
                
            except KeyboardInterrupt:
                print("\nShutting down worker...")
                self.running = False
                break
            except Exception as e:
                print(f"Error in main loop: {e}")
                time.sleep(self.heartbeat_interval)
        
        print("Worker stopped")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Waverless GPU Worker")
    parser.add_argument("--config", help="Path to config file", default="config.json")
    parser.add_argument("--install", action="store_true", help="Install as Windows service")
    parser.add_argument("--uninstall", action="store_true", help="Uninstall Windows service")
    parser.add_argument("--run", action="store_true", help="Run worker (for service mode)")
    args = parser.parse_args()
    
    # Handle installation
    if args.install:
        success = install_service()
        sys.exit(0 if success else 1)
    
    # Handle uninstallation
    if args.uninstall:
        success = uninstall_service()
        sys.exit(0 if success else 1)
    
    # Run worker
    if args.run:
        config_path = os.path.join(INSTALL_DIR, "config.json")
        if not Path(config_path).exists():
            print(f"ERROR: Config file not found at {config_path}")
            print("Please install first with --install")
            sys.exit(1)
        
        worker = WaverlessWorker(config_path)
        worker.run()
        sys.exit(0)
    
    # Default: show usage
    parser.print_help()
    print()
    print("Quick start:")
    print("  WaverlessWorker.exe --install   # Install as Windows service")
    print("  WaverlessWorker.exe --uninstall # Uninstall Windows service")
    print("  WaverlessWorker.exe --run      # Run worker (for service)")
    print()
    print("For one-click installation, just run: WaverlessWorker.exe")

if __name__ == "__main__":
    # Check if no arguments provided - auto-install
    if len(sys.argv) == 1:
        print("Waverless GPU Worker - Single-File Installer & Worker")
        print()
        print("This will install the Waverless GPU Worker as a Windows service.")
        print()
        response = input("Continue with installation? (y/n): ")
        if response.lower() == 'y':
            success = install_service()
            sys.exit(0 if success else 1)
        else:
            print("Installation cancelled")
            sys.exit(0)
    
    main()

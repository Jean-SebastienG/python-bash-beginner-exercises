import os
import subprocess
import shutil
from pathlib import Path

# Environment variables (like bash: $HOME, $PATH)
home_path = os.environ.get('HOME', '/tmp')
path_dirs = os.environ.get('PATH', '').split(os.pathsep)

# Run system commands (like bash: $(command))
result = subprocess.run(['ls', '-la'], capture_output=True, text=True)
if result.returncode == 0:
    print(f"Command output:\n{result.stdout}")

# Check if commands exist (like bash: which command)
git_path = shutil.which('git')
has_docker = shutil.which('docker') is not None

# File operations (like bash: cp, mv, rm)
source = Path('important.txt')
backup = Path('backups') / f'important_{datetime.now().strftime("%Y%m%d")}.txt'
backup.parent.mkdir(exist_ok=True)
shutil.copy2(source, backup)  # Copy with metadata

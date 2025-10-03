from pathlib import Path
import glob
from datetime import datetime, timedelta

# Find files using patterns (like bash: ls *.py)
python_files = list(Path('.').glob('*.py'))
all_text_files = list(Path('.').rglob('*.txt'))  # Recursive search

# Complex pattern matching
log_files = glob.glob('/var/log/**/*.log', recursive=True)
config_files = list(Path('/etc').glob('**/*conf*'))

# Filter files by age and size
week_ago = datetime.now() - timedelta(days=7)
recent_large_files = [
    f for f in Path('.').rglob('*') 
    if f.is_file() and f.stat().st_mtime > week_ago.timestamp() 
    and f.stat().st_size > 1024*1024  # Files > 1MB modified in last week
]

from pathlib import Path
import os

# Create Path objects - works on Windows, Mac, Linux
current_dir = Path.cwd()
home_dir = Path.home()
config_file = Path("config") / "settings.ini"  # Cross-platform path joining

# Check file/directory existence and properties
if config_file.exists():
    print(f"Config file size: {config_file.stat().st_size} bytes")

# Create directories and files safely
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)  # Won't fail if directory exists
log_file = log_dir / "app.log"
log_file.touch()  # Create empty file if it doesn't exist

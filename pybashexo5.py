import fileinput
from pathlib import Path
import json
import re
from collections import defaultdict, Counter

# Build a log analysis pipeline
def analyze_log_files(log_pattern, output_dir):
    log_files = list(Path('.').glob(log_pattern))
    stats = defaultdict(int)
    error_patterns = Counter()
    
    # Process all matching log files
    with fileinput.input(files=[str(f) for f in log_files]) as logs:
        for line in logs:
            stats['total_lines'] += 1
            if 'ERROR' in line:
                stats['errors'] += 1
                # Extract error pattern using regex
                match = re.search(r'ERROR.*?(\w+Exception)', line)
                if match:
                    error_patterns[match.group(1)] += 1
    
    # Generate report
    report = {
        'files_processed': len(log_files),
        'statistics': dict(stats),
        'top_errors': dict(error_patterns.most_common(5))
    }
    
    # Save results
    output_path = Path(output_dir) / 'log_analysis.json'
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2))
    
    return report

# Usage
report = analyze_log_files('**/*.log', 'reports')

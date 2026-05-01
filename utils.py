import os
import shutil

def setup_directories():
    """Create required directories"""
    dirs = [
        "data/input_videos",
        "data/output_frames", 
        "data/violation_reports"
    ]
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)

def save_report(violations, filename="violation_report.txt"):
    """Save violation report"""
    with open(f"data/violation_reports/{filename}", "w") as f:
        f.write("🚨 TRAFFIC VIOLATION REPORT\n")
        f.write("="*50 + "\n\n")
        for violation in violations:
            f.write(f"• {violation}\n")
    print(f"📄 Report saved: data/violation_reports/{filename}")
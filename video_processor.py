import cv2
import os
import numpy as np
from detector import TrafficViolationDetector
import time

class VideoProcessor:
    def __init__(self, video_path, frame_interval=30):
        self.video_path = video_path
        self.frame_interval = frame_interval  # Process every 30th frame
        self.cap = cv2.VideoCapture(video_path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        
    def detect_violations(self, detector, max_frames=100):
        """Process video and detect violations"""
        violations = set()  # Use set to avoid duplicates
        frame_count = 0
        
        os.makedirs("data/output_frames", exist_ok=True)
        
        while frame_count < max_frames:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            if frame_count % self.frame_interval == 0:
                # Save frame
                frame_path = f"data/output_frames/frame_{frame_count:04d}.jpg"
                cv2.imwrite(frame_path, frame)
                
                # Detect violations
                frame_violations, caption = detector.detect_violation(frame_path)
                for violation in frame_violations:
                    violations.add(violation)
                
                print(f"Frame {frame_count}: {caption} -> {frame_violations}")
            
            frame_count += 1
        
        self.cap.release()
        return list(violations)
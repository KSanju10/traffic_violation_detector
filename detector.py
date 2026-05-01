import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import re

class TrafficViolationDetector:
    def __init__(self, model_name="Salesforce/blip-image-captioning-large"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.processor = BlipProcessor.from_pretrained(model_name)
        self.model = BlipForConditionalGeneration.from_pretrained(model_name).to(self.device)
        
        # Violation patterns
        self.violation_patterns = {
            "no_helmet": [
                r"person.*bike.*without.*helmet",
                r"rider.*no helmet",
                r"bike.*helmetless"
            ],
            "no_parking": [
                r"car.*parked.*no[- ]parking",
                r"vehicle.*no[- ]parking zone"
            ],
            "red_light": [
                r"vehicle.*red light",
                r"crossing.*red signal"
            ],
            "two_riders": [
                r"two.*rider.*bike",
                r"bike.*two person"
            ]
        }
    
    def detect_violation(self, image_path):
        """Analyze single image and detect violations"""
        image = Image.open(image_path).convert('RGB')
        
        inputs = self.processor(image, return_tensors="pt").to(self.device)
        out = self.model.generate(**inputs, max_length=50, num_beams=5)
        caption = self.processor.decode(out[0], skip_special_tokens=True).lower()
        
        violations = self._check_violations(caption)
        return violations, caption
    
    def _check_violations(self, caption):
        """Check caption against violation patterns"""
        violations = []
        
        for violation_type, patterns in self.violation_patterns.items():
            for pattern in patterns:
                if re.search(pattern, caption):
                    violations.append(self._format_violation(violation_type, caption))
                    break
        
        return violations
    
    def _format_violation(self, violation_type, caption):
        """Format violation message"""
        mappings = {
            "no_helmet": "Rider without helmet detected",
            "no_parking": "Car parked in no-parking zone",
            "red_light": "Vehicle crossing red light",
            "two_riders": "Two riders on a bike without helmets detected"
        }
        return mappings.get(violation_type, f"Violation detected: {caption}")
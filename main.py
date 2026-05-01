import os
import streamlit as st
from detector import TrafficViolationDetector
from video_processor import VideoProcessor
import cv2

st.set_page_config(page_title="Traffic Violation Detector", layout="wide")

st.title("🚦 Multimodal AI Traffic Violation Detector")
st.markdown("**SDG 11: Sustainable Cities & Communities**")

# Initialize detector
@st.cache_resource
def load_detector():
    return TrafficViolationDetector()

detector = load_detector()

# File uploader
uploaded_file = st.file_uploader("Upload Traffic Video", type=['mp4', 'avi', 'mov'])

if uploaded_file is not None:
    # Save uploaded file
    with open("temp_video.mp4", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.video(uploaded_file)
    
    if st.button("🚨 DETECT VIOLATIONS"):
        with st.spinner("Analyzing video..."):
            # Process video
            processor = VideoProcessor("temp_video.mp4")
            violations = processor.detect_violations(detector)
        
        # Display results
        st.success("✅ Analysis Complete!")
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📋 Violation Report")
            for i, violation in enumerate(violations, 1):
                st.write(f"{i}. **{violation}**")
        
        with col2:
            st.subheader("📊 Summary")
            st.metric("Total Violations", len(violations))
            if violations:
                st.success("⚠️ Violations DETECTED!")
            else:
                st.info("✅ No violations found")
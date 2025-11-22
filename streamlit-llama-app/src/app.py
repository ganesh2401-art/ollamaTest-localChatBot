import streamlit as st
from PIL import Image
import os
from utils.image_processing import preprocess_image
from utils.text_to_audio import text_to_audio
from utils.llama_integration import summarize_image

def main():
    st.title("Image Summarization and Audio Generation App")
    
    # Sidebar for image upload
    st.sidebar.header("Upload Image")
    uploaded_file = st.sidebar.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        # Process the uploaded image
        image = Image.open(uploaded_file)
        
        # Create two columns for side-by-side display
        col1, col2 = st.columns(2)
        
        with col1:
            st.image(image, caption='Uploaded Image', use_container_width=True)
        
        # Summarize the image using LLM
        summary = summarize_image(image)
        st.write("Summary:")
        st.write(summary)
        
        # Generate audio from the summary
        audio_file_path = text_to_audio(summary)
        
        with col2:
            st.image(image, caption='Processed Image', use_container_width=True)
        
        # Display the audio player below the images
        st.audio(audio_file_path, format='audio/mp3')

if __name__ == "__main__":
    main()
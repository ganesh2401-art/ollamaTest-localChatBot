# Streamlit Llama App

This project is a Streamlit application that allows users to upload an image, summarizes the image using the Ollama LLM (llama3.2-vision), generates an audio file of the summary using gtts, and displays the uploaded and processed image side by side with an audio player below.

## Features

- Image upload functionality
- Image summarization using LLM
- Audio generation from text summary
- Side-by-side display of uploaded and processed images
- Audio player for listening to the generated audio

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd streamlit-llama-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the Streamlit application, use the following command:

```
streamlit run src/app.py
```

Once the application is running, you can upload an image in the sidebar. The application will process the image, summarize it, and provide an audio file of the summary. The uploaded and processed images will be displayed side by side, along with an audio player for the generated audio.

## Dependencies

The project requires the following Python packages:

- Streamlit
- gtts
- Pillow (for image processing)
- requests (for API calls to the LLM)

Make sure to check the `requirements.txt` file for the complete list of dependencies.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.

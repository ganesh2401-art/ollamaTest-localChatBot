from ollama import chat
from PIL import Image
import os

def summarize_image(image: Image.Image) -> str:
    """
    Summarizes the content of the uploaded image using the Ollama LLM (llama3.2-vision).
    
    Args:
        image (Image.Image): The uploaded image to be summarized.
        
    Returns:
        str: The summary of the image content.
    """
    # Save the image temporarily to pass its path to the API
    temp_image_path = "temp_image.jpg"
    image.save(temp_image_path, format="JPEG")

    # Call the LLM to summarize the image
    response = chat(
        model='llama3.2-vision',
        messages=[
            {
                'role': 'user',
                'content': 'What is in this image?',
                'images': [temp_image_path]
            }
        ]
    )

    # Clean up the temporary image file
    os.remove(temp_image_path)

    # Return the summary from the response
    if 'message' in response and 'content' in response['message']:
        return response['message']['content']
    else:
        raise Exception("Unexpected response format: " + str(response))
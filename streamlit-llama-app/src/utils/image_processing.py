from PIL import Image
import numpy as np

def preprocess_image(image: Image) -> np.ndarray:
    """
    Preprocess the uploaded image for LLM summarization.
    This may include resizing, normalization, or any other necessary transformations.
    """
    # Resize the image to a fixed size (e.g., 224x224) for the model
    image = image.resize((224, 224))
    # Convert the image to a numpy array
    image_array = np.array(image)
    # Normalize the image array if necessary
    image_array = image_array / 255.0
    return image_array

def extract_image_features(image_array: np.ndarray) -> dict:
    """
    Extract features from the image array that can be used for summarization.
    This function can be expanded based on the requirements of the LLM.
    """
    # Placeholder for feature extraction logic
    features = {
        'shape': image_array.shape,
        'mean_color': np.mean(image_array, axis=(0, 1)).tolist()
    }
    return features
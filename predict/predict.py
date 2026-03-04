from PIL import Image
import numpy as np

def predict_model(model, image_path, class_names, target_size=(64,64), channels=3):
    """
    Predict the class of a single image using a trained CNN model.

    Args:
        model: trained CNN model
        image_path: path to the image to predict
        class_names: list of class names in same order as training
        target_size: (height, width) to resize image
        channels: 3 for RGB, 1 for grayscale

    Returns:
        predicted_class_name: string
        predicted_class_index: int
        probabilities: np.array of class probabilities
    """
    # Load & preprocess image
    img = Image.open(image_path).convert("RGB" if channels==3 else "L")
    img = img.resize(target_size)
    img_array = np.array(img)/255.0
    img_array = np.expand_dims(img_array, 0)  # batch dimension

    # Predict
    probabilities = model.predict(img_array)
    predicted_class_index = np.argmax(probabilities)
    predicted_class_name = class_names[predicted_class_index]

    return predicted_class_name, predicted_class_index, probabilities
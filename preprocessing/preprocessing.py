import os
from PIL import Image
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator

def preprocess_dataset(dataset_folder, preprocessed_folder="Preprocessed Image", 
                       target_size=(64,64), augment=False):
    """
    Reads images from Dataset folder, resizes, normalizes, optionally applies data augmentation,
    and saves them to Preprocessed folder for training.
    """
    os.makedirs(preprocessed_folder, exist_ok=True)
    
    class_names = [cls for cls in os.listdir(dataset_folder) 
                   if os.path.isdir(os.path.join(dataset_folder, cls))]

    datagen = None
    if augment:
        # Data augmentation generator
        datagen = ImageDataGenerator(
            rotation_range=20,
            width_shift_range=0.1,
            height_shift_range=0.1,
            shear_range=0.1,
            zoom_range=0.1,
            horizontal_flip=True,
            fill_mode='nearest'
        )

    for cls in class_names:
        class_folder = os.path.join(dataset_folder, cls)
        save_class_folder = os.path.join(preprocessed_folder, cls)
        os.makedirs(save_class_folder, exist_ok=True)

        for i, file in enumerate(os.listdir(class_folder)):
            try:
                file_path = os.path.join(class_folder, file)
                img = Image.open(file_path).convert("RGB")   # convert to RGB
                img = img.resize(target_size)
                img_array = np.array(img) / 255.0           # normalize 0-1

                # Save original preprocessed image
                img_save = Image.fromarray((img_array*255).astype(np.uint8))
                img_save.save(os.path.join(save_class_folder, file))

                # Apply augmentation if needed
                if augment:
                    img_array_exp = np.expand_dims(img_array, 0)  # shape (1,H,W,C)
                    aug_iter = datagen.flow(img_array_exp, batch_size=1)
                    for j in range(3):  # generate 3 augmented images per original
                        batch = next(aug_iter)
                        aug_img = (batch[0]*255).astype(np.uint8)
                        aug_save = Image.fromarray(aug_img)
                        aug_save.save(os.path.join(save_class_folder, f"{cls}_aug{i}_{j}.jpg"))

            except Exception as e:
                print(f"Error processing {file_path}: {e}")
    
    return preprocessed_folder, class_names
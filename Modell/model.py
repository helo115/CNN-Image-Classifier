import tensorflow as tf
from tensorflow.keras import layers,models
def cnn_model(num_classes,channel):
    model=models.Sequential()


# -------- Conv Layer 1 --------
    model.add(layers.Conv2D(
        filters=32,
        kernel_size=(3,3),
        padding='same',
        strides=(1,1),
        activation='relu',
        input_shape=(64,64,channel)
    ))
    model.add(layers.MaxPooling2D((2, 2)))

# -------- Conv Layer 2 --------
    model.add(layers.Conv2D(
        filters=64,
        kernel_size=(3, 3),
        padding='valid',
        strides=(1,1),
        activation='relu'))
    model.add(layers.MaxPooling2D((2, 2)))

# -------- Conv Layer 3 --------
    model.add(layers.Conv2D(
        filters=128,
        kernel_size=(3, 3),
        padding='valid',
        strides=(1,1),
        activation='relu'))
    model.add(layers.MaxPooling2D((2, 2)))

    # Flatten
    model.add(layers.Flatten())

    # Fully connected layer
    model.add(layers.Dense(128, activation='relu'))

    # Output layer
    model.add(layers.Dense(num_classes, activation='softmax'))

    return model
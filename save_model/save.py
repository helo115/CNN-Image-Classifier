# save_model/save_model.py
def save_model(model, file_path="cnn_model.h5"):
    model.save(file_path)
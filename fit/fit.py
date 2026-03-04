import streamlit as st
def fit_model(model, X_train, y_train, epochs=10, batch_size=64):

    history = {"accuracy":[], "val_accuracy":[], "loss":[], "val_loss":[]}

    progress_bar = st.progress(0)

    for epoch in range(epochs):
        hist = model.fit(
            X_train,
            y_train,
            epochs=1,
            batch_size=batch_size,
            validation_split=0.2,
            verbose=0
        )

        history["accuracy"].append(hist.history["accuracy"][0])
        history["val_accuracy"].append(hist.history["val_accuracy"][0])
        history["loss"].append(hist.history["loss"][0])
        history["val_loss"].append(hist.history["val_loss"][0])

        progress_bar.progress((epoch + 1) / epochs)

    return model, history
#import streamlit as st
#import os

#no_of_classes=int(st.number_input("No Of Classes",step=1,value=1))
#class_name=[]
#for i in range(no_of_classes):
#    name=st.text_input(f"Enter Class {i+1} Name",key=i)
 #   class_name.append(name)

#st.write(class_name)

#dataset_folder="Dataset"

#os.makedirs(dataset_folder,exist_ok=True)

#for cls in class_name:
#    class_folder = os.path.join(dataset_folder, cls)
#    os.makedirs(class_folder, exist_ok=True)

#st.sidebar.header("Upload Images / Webcam")

#selected_class = st.sidebar.selectbox("Select Class", class_names)

#upload_option = st.sidebar.radio("Choose method", ["Upload Images", "Take from Webcam"])


# ------------------ Step 4: Upload Images ------------------
#class_folder = os.path.join(dataset_folder, selected_class)

#if upload_option == "Upload Images":
#    uploaded_files = st.file_uploader(
#        f"Upload images for {selected_class}", 
#        type=["png","jpg","jpeg"],
 #       accept_multiple_files=True
  #  )
   # if uploaded_files:
   #     for file in uploaded_files:
   #         save_path = os.path.join(class_folder, file.name)
   #         with open(save_path, "wb") as f:
   #             f.write(file.getbuffer())
   #     st.success(f"{len(uploaded_files)} images saved to {selected_class} folder!")

# ------------------ Step 5: Capture from Webcam ------------------
#elif upload_option == "Take from Webcam":
#    img = st.camera_input(f"Take picture for {selected_class}")
#    if img:
#        # Generate unique filename
#        count = len(os.listdir(class_folder)) + 1
#        file_path = os.path.join(class_folder, f"{selected_class}_{count}.jpg")
#        with open(file_path, "wb") as f:
#            f.write(img.getbuffer())
#        st.success(f"Image saved to {selected_class} folder!")

# app.py
# app.py
# app.py

#import streamlit as st
#import os
#import uuid
#import shutil
#import numpy as np
#import pandas as pd
#from PIL import Image
#import matplotlib.pyplot as plt

#from Modell.model import cnn_model
#from compile.compile import compile_model
#from fit.fit import fit_model
#from save_model.save import save_model
#from predict.predict import predict_model
#from preprocessing.preprocessing import preprocess_dataset
#from Evaluate.plot import plot_confusion_matrix, top_k_accuracy

# ====================== PAGE CONFIG ======================
#st.set_page_config(
#    page_title="Ultimate CNN Trainer",
#    page_icon="🤖",
#    layout="wide"
#)

# ====================== STYLING ======================
#st.markdown("""
#<style>
#body {background-color: #0E1117; color: white;}
#.stButton>button {background-color: #6C63FF; color: white; border-radius: 8px; height: 3em;}
#.stTabs [data-baseweb="tab"] {font-size: 16px; font-weight: bold;}
#</style>
#""", unsafe_allow_html=True)

# ====================== SESSION ======================
#if "session_id" not in st.session_state:
#    st.session_state.session_id = str(uuid.uuid4())[:8]

#if "model" not in st.session_state:
#    st.session_state.model = None

#if "class_names" not in st.session_state:
#    st.session_state.class_names = None

#if "X_val" not in st.session_state:
#    st.session_state.X_val = None

#if "y_val" not in st.session_state:
#    st.session_state.y_val = None

#if "uploaded_counts" not in st.session_state:
#    st.session_state.uploaded_counts = {}

#session_id = st.session_state.session_id
#dataset_folder = f"Dataset_{session_id}"
#preprocessed_folder = f"Preprocessed_{session_id}"
#model_path = f"trained_model_{session_id}.h5"

#os.makedirs(dataset_folder, exist_ok=True)

# ====================== RESET SESSION ======================
#with st.sidebar:
#    if st.button("🔄 Reset Session"):
#        shutil.rmtree(dataset_folder, ignore_errors=True)
#        shutil.rmtree(preprocessed_folder, ignore_errors=True)
#        if os.path.exists(model_path):
#            os.remove(model_path)
#        st.session_state.clear()
#        st.rerun()

# ====================== HEADER ======================
#st.title("🤖 Ultimate CNN Trainer")
#st.caption(f"Session ID: {session_id}")
#st.write("---")

# ====================== SIDEBAR: CREATE CLASSES ======================
#with st.sidebar:
#    st.header("📂 Create Classes")
#    num_classes = st.number_input("How many classes?", min_value=1, max_value=20, value=2)
#    class_names_temp = []
#    for i in range(1, num_classes + 1):
#        cls_name = st.text_input(f"Class {i} Name")
#        class_names_temp.append(cls_name)

#    if st.button("Create Classes"):
#        created = 0
#        for cls_name in class_names_temp:
#            if cls_name.strip():
#                os.makedirs(os.path.join(dataset_folder, cls_name), exist_ok=True)
#                created += 1
#        st.success(f"{created} class(es) created successfully!")

# ====================== SIDEBAR: UPLOAD & SAVE IMAGES ======================
#existing_classes = sorted([cls for cls in os.listdir(dataset_folder) if os.path.isdir(os.path.join(dataset_folder, cls))])

#if existing_classes:
#    st.sidebar.subheader("Add Images to Class")
#    selected_class = st.sidebar.selectbox("Select Class", existing_classes)

#    uploaded_files = st.sidebar.file_uploader("Upload Images", type=["jpg","jpeg","png"], accept_multiple_files=True, key=f"uploader_{selected_class}")
#    camera_image = st.sidebar.camera_input("Take Picture", key=f"camera_{selected_class}")

#    if st.sidebar.button("💾 Save Images", key=f"save_{selected_class}"):
#        if selected_class not in st.session_state.uploaded_counts:
#           st.session_state.uploaded_counts[selected_class] = len([
#                f for f in os.listdir(os.path.join(dataset_folder, selected_class))
#                if f.lower().endswith(('.jpg','.jpeg','.png'))
#            ])
#
#       saved_count = 0
#        if uploaded_files:
#            for file in uploaded_files:
#                save_path = os.path.join(dataset_folder, selected_class, file.name)
#                with open(save_path, "wb") as f:
#                    f.write(file.getbuffer())
#                saved_count += 1
#
#        if camera_image:
#            count = st.session_state.uploaded_counts[selected_class] + 1
#            file_path = os.path.join(dataset_folder, selected_class, f"{selected_class}_{count}.jpg")
#            with open(file_path, "wb") as f:
#                f.write(camera_image.getbuffer())
#            saved_count += 1
#
#        st.session_state.uploaded_counts[selected_class] += saved_count
#        st.success(f"{saved_count} image(s) saved for class '{selected_class}'!")
#
#    # Bar chart of saved images
#    counts = []
#    for cls in existing_classes:
#        counts.append(st.session_state.uploaded_counts.get(cls, len([
#            f for f in os.listdir(os.path.join(dataset_folder, cls))
#            if f.lower().endswith(('.jpg','.jpeg','.png'))
#        ])))
#    df = pd.DataFrame({"Class": existing_classes, "Images": counts})
#    st.bar_chart(df.set_index("Class"))

# ====================== TABS ======================
#tab1, tab2, tab3, tab4, tab5 = st.tabs(["🖼 Preprocess", "⚡ Train", "💾 Save", "🔮 Predict", "📊 Evaluate"])

# ====================== TAB 1: PREPROCESS ======================
#with tab1:
#    st.header("Preprocess Dataset")
#    if st.button("Start Preprocessing"):
#        with st.spinner("Processing images..."):
#            preprocess_dataset(dataset_folder, preprocessed_folder=preprocessed_folder, target_size=(64,64), augment=True)
#        classes = sorted([cls for cls in os.listdir(dataset_folder) if os.path.isdir(os.path.join(dataset_folder, cls))])
#        st.session_state.class_names = classes
#        st.success("Preprocessing Completed!")

# ====================== TAB 2: TRAIN ======================
#with tab2:
#    st.header("Train CNN Model")

#    if os.path.exists(preprocessed_folder):
#        X, y = [], []
#        class_names = sorted([cls for cls in os.listdir(preprocessed_folder) if os.path.isdir(os.path.join(preprocessed_folder, cls))])
#        if len(class_names) < 2:
#            st.warning("Need at least 2 classes to train.")
#        else:
#            class_to_index = {cls:i for i, cls in enumerate(class_names)}
#            for cls in class_names:
#                cls_folder = os.path.join(preprocessed_folder, cls)
#                for file in os.listdir(cls_folder):
#                    img = Image.open(os.path.join(cls_folder, file)).convert("RGB").resize((64,64))
#                    X.append(np.array(img)/255.0)
#                    y.append(class_to_index[cls])
#
#            X = np.array(X)
#            y = np.array(y)

#            from sklearn.model_selection import train_test_split
#            X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
#            st.session_state.X_val = X_val
#            st.session_state.y_val = y_val

#            st.write(f"Training Samples: {len(X_train)}")
#            st.write(f"Validation Samples: {len(X_val)}")

#            if st.button("Build & Compile Model"):
#                model = cnn_model(len(class_names), 3)
#                model = compile_model(model)
#                st.session_state.model = model
#                st.success("Model Ready!")

#            if st.button("Start Training"):
#                if st.session_state.model is None:
#                    st.warning("Build the model first!")
#                else:
#                    epochs = st.number_input("Epochs", value=10, min_value=1)
#                    with st.spinner("Training..."):
#                        model, history = fit_model(st.session_state.model, X_train, y_train, epochs=epochs)
#                        st.session_state.model = model
#                    st.success("Training Completed!")

#                    fig1 = plt.figure()
#                    plt.plot(history['accuracy'])
#                    plt.plot(history['val_accuracy'])
#                    plt.legend(["Train", "Validation"])
#                    plt.title("Accuracy")
#                    st.pyplot(fig1)

                    # Loss plot
#                    fig2 = plt.figure()
#                    plt.plot(history['loss'])
#                    plt.plot(history['val_loss'])
#                    plt.legend(["Train", "Validation"])
#                    plt.title("Loss")
#                    st.pyplot(fig2)

# ====================== TAB 3: SAVE ======================
#with tab3:
#    st.header("Save Model")
#    if st.session_state.model is not None:
#        if st.button("Save Model"):
#            save_model(st.session_state.model, model_path)
#            st.success("Model Saved!")
#
#        if os.path.exists(model_path):
#            with open(model_path, "rb") as f:
#                st.download_button("📥 Download Model", data=f, file_name="trained_model.h5")
#        else:
#            st.info("Save the model first.")
#    else:
#        st.warning("Train model first!")

# ====================== TAB 4: PREDICT ======================
#with tab4:
#    st.header("Predict Image")
#    if st.session_state.model is not None:
#        img_file = st.file_uploader("Upload Image", type=["jpg","jpeg","png"])
#        if img_file:
#            temp_path = f"temp_{session_id}.jpg"
#            with open(temp_path, "wb") as f:
#                f.write(img_file.getbuffer())

#            pred_name, pred_index, probs = predict_model(
#                st.session_state.model,
#                temp_path,
#                st.session_state.class_names,
#                target_size=(64,64),
#                channels=3
#            )

#            st.image(img_file, width=250)
#            st.success(f"Prediction: {pred_name}")
#            st.write("Probabilities:", probs)
#    else:
#        st.warning("Train model first!")

# ====================== TAB 5: EVALUATE ======================
#with tab5:
#    st.header("Evaluation")
#    if st.session_state.model is not None and st.session_state.X_val is not None:
#        if st.button("Show Confusion Matrix"):
#            y_pred = np.argmax(st.session_state.model.predict(st.session_state.X_val), axis=1)
#            fig = plot_confusion_matrix(st.session_state.y_val, y_pred, st.session_state.class_names)
#            st.pyplot(fig)

#        if st.button("Top-3 Accuracy"):
#            acc = top_k_accuracy(st.session_state.model, st.session_state.X_val, st.session_state.y_val, k=3)
#            st.success(f"Top-3 Accuracy: {acc:.4f}")
#    else:
#        st.warning("Train model first!")
import streamlit as st
import os
import uuid
import shutil
import numpy as np
import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt

# Your custom module imports
from Modell.model import cnn_model
from compile.compile import compile_model
from fit.fit import fit_model
from save_model.save import save_model
from predict.predict import predict_model
from preprocessing.preprocessing import preprocess_dataset
from Evaluate.plot import plot_confusion_matrix, top_k_accuracy
from sklearn.model_selection import train_test_split

# ====================== PAGE CONFIG ======================
st.set_page_config(
    page_title="VisionAI | Ultimate CNN Studio",
    page_icon="🧠",
    layout="wide"
)

# ====================== NEON GLASS-MORPHISM STYLING ======================
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background: radial-gradient(circle, #1a1a2e 0%, #16213e 100%);
        color: #e94560;
    }

    /* FIX: SIDEBAR TEXT VISIBILITY (White instead of black) */
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] label, 
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] .stMarkdown {
        color: #ffffff !important;
    }

    /* Glass Cards */
    div[data-testid="stVerticalBlock"] > div.element-container:has(iframe) {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px 10px 0px 0px;
        color: white;
        padding: 0px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #6C63FF !important;
        border-bottom: 3px solid #00fff2 !important;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #6C63FF, #3f37c9);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: bold;
        transition: 0.3s;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0px 0px 20px rgba(108, 99, 255, 0.6);
    }

    /* Sidebar Background */
    [data-testid="stSidebar"] {
        background-color: #0f3460;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# ====================== SESSION STATE ======================
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())[:8]
if "model" not in st.session_state:
    st.session_state.model = None
if "class_names" not in st.session_state:
    st.session_state.class_names = None
if "X_val" not in st.session_state:
    st.session_state.X_val = None
if "y_val" not in st.session_state:
    st.session_state.y_val = None

session_id = st.session_state.session_id
dataset_folder = f"Dataset_{session_id}"
preprocessed_folder = f"Preprocessed_{session_id}"
model_path = f"trained_model_{session_id}.h5"

os.makedirs(dataset_folder, exist_ok=True)

# ====================== SIDEBAR ======================
with st.sidebar:
    st.title("🤖 Control Center")
    st.write(f"**Session ID:** `{session_id}`")
    
    if st.button("🔄 Reset Environment"):
        shutil.rmtree(dataset_folder, ignore_errors=True)
        shutil.rmtree(preprocessed_folder, ignore_errors=True)
        if os.path.exists(model_path): os.remove(model_path)
        st.session_state.clear()
        st.rerun()
    
    st.markdown("---")
    st.header("📂 Data Architect")
    num_classes = st.number_input("How many classes?", 1, 20, 2)
    
    class_names_input = []
    for i in range(1, num_classes + 1):
        cls_name = st.text_input(f"Class {i} Name", key=f"cls_input_{i}")
        class_names_input.append(cls_name)

    if st.button("Create Structure"):
        for name in class_names_input:
            if name.strip():
                os.makedirs(os.path.join(dataset_folder, name), exist_ok=True)
        st.success("Structure Synchronized!")

    # Dynamic detection of class folders
    existing_classes = sorted([cls for cls in os.listdir(dataset_folder) if os.path.isdir(os.path.join(dataset_folder, cls))])
    
    if existing_classes:
        st.markdown("---")
        selected_class = st.selectbox("Select Target Class", existing_classes)
        uploaded_files = st.file_uploader("Upload Images", type=["jpg","jpeg","png"], accept_multiple_files=True, key=f"files_{selected_class}")
        camera_image = st.camera_input("Quick Snap", key=f"cam_{selected_class}")

        if st.button("💾 Save to Dataset", key=f"save_btn_{selected_class}"):
            save_count = 0
            # Save uploaded files
            if uploaded_files:
                for f in uploaded_files:
                    with open(os.path.join(dataset_folder, selected_class, f.name), "wb") as file:
                        file.write(f.getbuffer())
                    save_count += 1
            
            # Save camera snap
            if camera_image:
                # Use current folder count to index the camera image uniquely
                current_files = len(os.listdir(os.path.join(dataset_folder, selected_class)))
                with open(os.path.join(dataset_folder, selected_class, f"snap_{current_files+1}.jpg"), "wb") as file:
                    file.write(camera_image.getbuffer())
                save_count += 1
            
            st.success(f"Saved {save_count} files to {selected_class}")
            st.rerun()

# ====================== MAIN DASHBOARD ======================
st.title("🧠 VisionAI CNN Studio")
st.info(f"**Session Engine Active** | ID: `{session_id}` | Status: {'🟢 Model Loaded' if st.session_state.model else '⚪ Idle'}")

# FIXED BAR CHART LOGIC: Always scans folders directly to ensure 0% data bleeding between classes
if existing_classes:
    stats = []
    for cls in existing_classes:
        path = os.path.join(dataset_folder, cls)
        # Scan folder for valid image extensions
        count = len([f for f in os.listdir(path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        stats.append({"Class Name": cls, "Image Count": count})
    
    df = pd.DataFrame(stats)
    st.subheader("📊 Live Dataset Distribution")
    st.bar_chart(df.set_index("Class Name"))



tab1, tab2, tab3, tab4, tab5 = st.tabs(["💎 Preprocess", "🚀 Train", "💾 Export", "🔮 Predict", "📊 Analytics"])

# --- TAB 1: PREPROCESS ---
with tab1:
    st.header("Dataset Optimization")
    if st.button("Run Preprocessing Pipeline"):
        if not existing_classes:
            st.warning("No classes detected. Create folders and add images first!")
        else:
            with st.spinner("Augmenting and Resizing..."):
                preprocess_dataset(dataset_folder, preprocessed_folder=preprocessed_folder, target_size=(64,64), augment=True)
                st.session_state.class_names = sorted([cls for cls in os.listdir(dataset_folder) if os.path.isdir(os.path.join(dataset_folder, cls))])
                st.success("Preprocessing Completed!")

# --- TAB 2: TRAIN ---
with tab2:
    st.header("Model Training")
    if os.path.exists(preprocessed_folder):
        col1, col2 = st.columns(2)
        with col1:
            epochs_val = st.number_input("Set Training Epochs", value=10, min_value=1)
        with col2:
            st.write("**Architecture:** Standard CNN")
            st.write(f"**Target Classes:** {len(st.session_state.class_names) if st.session_state.class_names else 0}")

        st.markdown("---")
        
        c_btn1, c_btn2 = st.columns(2)
        with c_btn1:
            if st.button("Build & Compile Model"):
                model = cnn_model(len(st.session_state.class_names), 3)
                model = compile_model(model)
                st.session_state.model = model
                st.success("Model Architecture Compiled!")
                # Reminder: result formatted string method call would be result.get_formatted()
                model.summary() 
        
        with c_btn2:
            if st.button("Start Training Sequence"):
                if st.session_state.model is None:
                    st.warning("Please Build & Compile the architecture first.")
                else:
                    # Load data from preprocessed folder
                    X, y = [], []
                    class_names = st.session_state.class_names
                    class_to_idx = {cls: i for i, cls in enumerate(class_names)}
                    
                    for cls in class_names:
                        folder = os.path.join(preprocessed_folder, cls)
                        for file in os.listdir(folder):
                            img = Image.open(os.path.join(folder, file)).convert("RGB").resize((64,64))
                            X.append(np.array(img)/255.0)
                            y.append(class_to_idx[cls])
                    
                    X_train, X_val, y_train, y_val = train_test_split(np.array(X), np.array(y), test_size=0.2)
                    st.session_state.X_val, st.session_state.y_val = X_val, y_val

                    with st.spinner(f"Training for {epochs_val} epochs..."):
                        model, history = fit_model(st.session_state.model, X_train, y_train, epochs=epochs_val)
                        st.session_state.model = model
                        st.success("Training Sequence Finished!")
                        
                        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12,4))
                        ax1.plot(history['accuracy'], label='Train'); ax1.plot(history['val_accuracy'], label='Val')
                        ax1.set_title('Accuracy Profile'); ax1.legend()
                        ax2.plot(history['loss'], label='Train'); ax2.plot(history['val_loss'], label='Val')
                        ax2.set_title('Loss Profile'); ax2.legend()
                        st.pyplot(fig)
    else:
        st.warning("Data not found. Please run the Preprocessing Pipeline.")

# --- TAB 3: SAVE ---
with tab3:
    if st.session_state.model:
        st.header("Export Model")
        if st.button("Save .h5 to Disk"):
            save_model(st.session_state.model, model_path)
            st.success("Model Serialized Successfully!")
        if os.path.exists(model_path):
            with open(model_path, "rb") as f:
                st.download_button("📥 Download Vision Model", f, file_name="vision_model.h5")
    else:
        st.warning("No trained model available to export.")

# --- TAB 4: PREDICT ---
with tab4:
    st.header("Real-time Inference")
    if st.session_state.model:
        img_input = st.file_uploader("Select Test Image", type=["jpg","png"])
        if img_input:
            t_path = f"tmp_pred_{session_id}.jpg"
            with open(t_path, "wb") as f: f.write(img_input.getbuffer())
            
            name, idx, probs = predict_model(st.session_state.model, t_path, st.session_state.class_names)
            
            p_col1, p_col2 = st.columns(2)
            with p_col1:
                st.image(img_input, caption="Inference Input", use_container_width=True)
            with p_col2:
                st.subheader(f"Prediction: **{name}**")
                st.write("**Confidence Map:**")
                st.write(probs)
    else:
        st.warning("Model training required for inference.")

# --- TAB 5: ANALYTICS ---
with tab5:
    st.header("Performance Analytics")
    if st.session_state.model and st.session_state.X_val is not None:
        if st.button("Generate Confusion Matrix"):
            y_pred = np.argmax(st.session_state.model.predict(st.session_state.X_val), axis=1)
            fig = plot_confusion_matrix(st.session_state.y_val, y_pred, st.session_state.class_names)
            st.pyplot(fig)
        
        # FIXED VISIBILITY: Using columns and bold styling for the Top-K score
        if st.button("Calculate Top-K Accuracy"):
            # THE BIG VISIBLE SCORE
            score = top_k_accuracy(st.session_state.model, st.session_state.X_val, st.session_state.y_val, k=2)
            
            # Custom HTML block for high visibility
            st.markdown(f"""
                <div class="big-score-container">
                    <div class="big-score-label">Overall Performance Score (Top-2)</div>
                    <div class="big-score-text">{score*100:.2f}%</div>
                </div>
            """, unsafe_allow_html=True)
            st.balloons()
    
    else:
        st.warning("Validation data and trained model required for analytics.")
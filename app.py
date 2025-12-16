import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image

MODEL_PATH = "my_model.keras"
IMG_SIZE = 224

CLASS_NAMES = [
    "No Diabetic Retinopathy",
    "Mild Diabetic Retinopathy",
    "Moderate Diabetic Retinopathy",
    "Severe Diabetic Retinopathy",
    "Proliferative Diabetic Retinopathy"
]

st.set_page_config(
    page_title="AI Eye Screening",
    layout="centered"
)

@st.cache_resource
def load_trained_model():
    return load_model(MODEL_PATH, compile=False)

model = load_trained_model()

def preprocess_image(img):
    img = img.convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE))
    arr = np.array(img) / 255.0
    return np.expand_dims(arr, axis=0)

def confidence_label(margin):
    if margin >= 30:
        return "High"
    elif margin >= 15:
        return "Moderate"
    else:
        return "Low"

st.markdown(
    "<h1 style='text-align:center;'>👁️ AI-Based Eye Screening</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:gray;'>Early detection support for diabetic eye disease</p>",
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Upload a retinal (fundus) image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Retinal Image", use_column_width=True)

    img_array = preprocess_image(image)
    preds = model.predict(img_array)[0]

    sorted_idx = np.argsort(preds)[::-1]
    top1, top2 = preds[sorted_idx[0]], preds[sorted_idx[1]]
    margin = (top1 - top2) * 100

    conf_level = confidence_label(margin)
    predicted_class = CLASS_NAMES[sorted_idx[0]]

    st.markdown("## 🔍 Screening Outcome")

    if sorted_idx[0] == 0:
        st.success(
            "🟢 **No visible abnormality detected**\n\n"
            "Your retinal image does not show signs of diabetic retinopathy. "
            "Regular eye checkups are still recommended."
        )
    else:
        st.error(
            "🔴 **Possible retinal abnormality detected**\n\n"
            "Signs consistent with diabetic retinopathy are observed. "
            "**Please consult an ophthalmologist for a clinical examination.**"
        )

    st.markdown(
        f"""
        ### 📌 AI Assessment Summary
        - **Most likely finding:** {predicted_class}
        - **Decision confidence:** {margin:.2f}% ({conf_level})
        """,
        unsafe_allow_html=True
    )

    st.subheader("📊 Probability Distribution (For Reference)")
    for i, cls in enumerate(CLASS_NAMES):
        st.progress(float(preds[i]), text=f"{cls}: {preds[i]*100:.2f}%")

    st.markdown("---")
    st.warning(
        "⚠ **Important:** This tool is an AI-assisted screening system, "
        "not a diagnostic device. Final diagnosis must be made by a certified eye specialist."
    )

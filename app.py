import streamlit as st
from ultralytics import YOLO
from PIL import Image
from pathlib import Path

st.set_page_config(
    page_title="Dental Caries Detection System",
    page_icon="🦷",
    layout="wide"
)

@st.cache_resource
def load_model():
    model_path = (
        Path(__file__).resolve().parent
        / "runs/detect/caries_extended_training/weights/best.pt"
    )
    return YOLO(str(model_path))

model = load_model()

st.title("AI-Based Dental Caries Detection System")

st.write(
    "Upload a dental X-ray image to identify "
    "potential dental caries using YOLOv8n."
)

st.sidebar.header("Detection Settings")

confidence = st.sidebar.slider(
    "Confidence Threshold",
    min_value=0.05,
    max_value=0.95,
    value=0.25,
    step=0.05
)

st.sidebar.info("Model: Extended YOLOv8n")

uploaded_file = st.file_uploader(
    "Upload Dental X-ray",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original X-ray")
        st.image(image, use_container_width=True)

    if st.button("Detect Dental Caries"):

        with st.spinner("Analysing dental X-ray..."):

            results = model.predict(
                source=image,
                conf=confidence,
                imgsz=640,
                device="mps",
                verbose=False
            )

            result = results[0]
            annotated_image = result.plot()

        with col2:
            st.subheader("Detection Results")
            st.image(
                annotated_image,
                channels="BGR",
                use_container_width=True
            )

        st.subheader("Detection Summary")

        count = len(result.boxes)

        st.metric("Potential Caries Detected", count)

        if count > 0:

            for i, box in enumerate(result.boxes):
                score = float(box.conf.item())

                st.write(
                    f"Detection {i + 1}: Caries | "
                    f"Confidence: {score:.2%}"
                )

        else:
            st.info(
                "No caries detected at the selected "
                "confidence threshold. This does not "
                "confirm the absence of dental caries."
            )

st.divider()

st.warning(
    "Disclaimer: This application is an academic "
    "research prototype. It is not clinically validated "
    "and must not be used as a substitute for "
    "professional dental diagnosis."
)
# Python In-built packages
from pathlib import Path
import PIL

# External packages
import streamlit as st

# Local Modules
import settings
import helper

# Setting page layout
st.set_page_config(
    page_title="Waste Classification using YOLOv8",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main page heading
st.title("Waste Classification using YOLOv8")

# Sidebar
st.sidebar.header("ML Model Config")

# Model Options
model_type = st.sidebar.radio(
    "Select Task", ['Detection'])

confidence = float(st.sidebar.slider(
    "Select Model Confidence", 25, 100, 40)) / 100

# Selecting Detection Or Segmentation
if model_type == 'Detection':
    model_path = Path(settings.DETECTION_MODEL)
elif model_type == 'Segmentation':
    model_path = Path(settings.SEGMENTATION_MODEL)

# Load Pre-trained ML Model
try:
    model = helper.load_model(model_path)
    
    # Display model classes in sidebar
    st.sidebar.header("🗑️ Detectable Waste Classes")
    if hasattr(model, 'names'):
        class_emojis = {
            'plastic': '🥤',
            'metal': '🥫',
            'paper': '📄',
            'glass': '🍾',
            'cardboard': '📦',
            'biodegradable': '🍎'
        }
        
        with st.sidebar.expander("View All Classes", expanded=False):
            for idx, name in model.names.items():
                emoji = class_emojis.get(name.lower(), '🗑️')
                st.write(f"{emoji} **{name.capitalize()}**")
            st.caption(f"Total: {len(model.names)} waste categories")
except Exception as ex:
    st.error(f"Unable to load model. Check the specified path: {model_path}")
    st.error(ex)

st.sidebar.header("Image/Video Config")
source_radio = st.sidebar.radio(
    "Select Source", settings.SOURCES_LIST)

source_img = None
# If image is selected
if source_radio == settings.IMAGE:
    source_img = st.sidebar.file_uploader(
        "Choose an image...", type=("jpg", "jpeg", "png", 'bmp', 'webp'))

    col1, col2 = st.columns(2)

    with col1:
        try:
            if source_img is None:
                default_image_path = str(settings.DEFAULT_IMAGE)
                default_image = PIL.Image.open(default_image_path)
                st.image(default_image_path, caption="Default Image",
                         use_container_width=True)
            else:
                uploaded_image = PIL.Image.open(source_img)
                st.image(source_img, caption="Uploaded Image",
                         use_container_width=True)
        except Exception as ex:
            st.error("Error occurred while opening the image.")
            st.error(ex)

    with col2:
        if source_img is None:
            default_detected_image_path = str(settings.DEFAULT_DETECT_IMAGE)
            default_detected_image = PIL.Image.open(
                default_detected_image_path)
            st.image(default_detected_image_path, caption='Detected Image',
                     use_container_width=True)
        else:
            if st.sidebar.button('Detect Objects'):
                res = model.predict(uploaded_image,
                                    conf=confidence
                                    )
                boxes = res[0].boxes
                res_plotted = res[0].plot()[:, :, ::-1]
                st.image(res_plotted, caption='Detected Image',
                         use_container_width=True)
                try:
                    # Count detections by class
                    detected_classes = {}
                    detection_details = []
                    
                    for box in boxes:
                        # Get class ID and confidence
                        class_id = int(box.cls[0])
                        confidence_score = float(box.conf[0])
                        class_name = model.names[class_id]
                        
                        # Count classes
                        if class_name not in detected_classes:
                            detected_classes[class_name] = 0
                        detected_classes[class_name] += 1
                        
                        # Store details
                        detection_details.append({
                            'class': class_name,
                            'confidence': confidence_score,
                            'bbox': box.xyxy[0].tolist()
                        })
                    
                    # Display summary
                    with st.expander("📊 Detection Summary", expanded=True):
                        if detected_classes:
                            st.success(f"✅ Detected {len(boxes)} object(s) across {len(detected_classes)} class(es)")
                            st.markdown("**Classes Detected:**")
                            for class_name, count in detected_classes.items():
                                emoji = {'plastic': '🥤', 'metal': '🥫', 'paper': '📄', 'glass': '🍾', 
                                        'cardboard': '📦', 'biodegradable': '🍎'}.get(class_name.lower(), '🗑️')
                                st.write(f"{emoji} **{class_name.capitalize()}**: {count} item(s)")
                            
                            st.markdown("---")
                            st.markdown("**Detailed Results:**")
                            for i, det in enumerate(detection_details, 1):
                                st.write(f"{i}. **{det['class'].capitalize()}** - Confidence: {det['confidence']:.2%}")
                        else:
                            st.warning("No objects detected. Try lowering the confidence threshold.")
                            
                except Exception as ex:
                    st.write("No image is uploaded yet!")
                    st.error(f"Error: {ex}")

elif source_radio == settings.WEBCAM:
    helper.play_webcam(confidence, model)

elif source_radio == settings.IP_CAMERA:
    helper.play_ip_camera(confidence, model)

else:
    st.error("Please select a valid source type!")



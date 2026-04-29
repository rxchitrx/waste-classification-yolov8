from ultralytics import YOLO
import streamlit as st
import cv2
import pickle
import settings
import os

# Fix OpenCV camera permission issue on macOS
os.environ['OPENCV_AVFOUNDATION_SKIP_AUTH'] = '1'

def get_available_cameras(max_cameras=10):
    """
    Detect all available cameras on the system.
    
    Returns:
        dict: Dictionary with camera index as key and camera name/index as value
    """
    available_cameras = {}
    
    for i in range(max_cameras):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            # Try to get camera name (works on some systems)
            backend_name = cap.getBackendName()
            available_cameras[i] = f"Camera {i} ({backend_name})"
            cap.release()
    
    return available_cameras

def load_model(model_path):
    """
    Loads a YOLO object detection model from the specified model_path.

    Parameters:
        model_path (str): The path to the YOLO model file.

    Returns:
        A YOLO object detection model.
    """
    try:
        # Load YOLO model from .pt file
        model = YOLO(str(model_path))
        return model
    except Exception as e:
        st.error(f"Error loading model from {model_path}: {str(e)}")
        # Fallback to yolov8n.pt if specified model fails
        try:
            weights_dir = settings.MODEL_DIR
            fallback_model = weights_dir / 'yolov8n.pt'
            st.warning(f"Using fallback model: {fallback_model}")
            model = YOLO(str(fallback_model))
            return model
        except Exception as fallback_error:
            st.error(f"Failed to load fallback model: {str(fallback_error)}")
            raise


def display_tracker_options(key_prefix="default"):
    display_tracker = st.radio("Display Tracker", ('Yes', 'No'), key=f"{key_prefix}_display_tracker")
    is_display_tracker = True if display_tracker == 'Yes' else False
    if is_display_tracker:
        tracker_type = st.radio("Tracker", ("bytetrack.yaml", "botsort.yaml"), key=f"{key_prefix}_tracker_type")
        return is_display_tracker, tracker_type
    return is_display_tracker, None


def _display_detected_frames(conf, model, st_frame, image, is_display_tracking=None, tracker=None, stats_container=None):
    """
    Display the detected objects on a video frame using the YOLOv8 model.

    Args:
    - conf (float): Confidence threshold for object detection.
    - model (YoloV8): A YOLOv8 object detection model.
    - st_frame (Streamlit object): A Streamlit object to display the detected video.
    - image (numpy array): A numpy array representing the video frame.
    - is_display_tracking (bool): A flag indicating whether to display object tracking (default=None).
    - tracker: Tracker configuration if tracking is enabled.
    - stats_container: Optional Streamlit container to display detection statistics.

    Returns:
    None
    """

    # Resize the image to a standard size
    image = cv2.resize(image, (720, int(720*(9/16))))

    # Display object tracking, if specified
    if is_display_tracking:
        res = model.track(image, conf=conf, persist=True, tracker=tracker)
    else:
        # Predict the objects in the image using the YOLOv8 model
        res = model.predict(image, conf=conf)

    # Plot the detected objects on the video frame
    res_plotted = res[0].plot()
    st_frame.image(res_plotted,
                   caption='Detected Video',
                   channels="BGR",
                   use_container_width=True
                   )
    
    # Display detection statistics if container provided
    if stats_container is not None:
        boxes = res[0].boxes
        if len(boxes) > 0:
            detected_classes = {}
            for box in boxes:
                class_id = int(box.cls[0])
                class_name = model.names[class_id]
                if class_name not in detected_classes:
                    detected_classes[class_name] = 0
                detected_classes[class_name] += 1
            
            # Create stats display
            stats_text = f"**Detected:** {len(boxes)} object(s) | "
            stats_text += ", ".join([f"{name}: {count}" for name, count in detected_classes.items()])
            stats_container.markdown(stats_text)
        else:
            stats_container.markdown("**No objects detected** - Try adjusting confidence or lighting")


def play_ip_camera(conf, model):
    """
    Plays an IP camera stream (e.g., from iPhone). Detects Objects in real-time using the YOLOv8 object detection model.

    Parameters:
        conf: Confidence of YOLOv8 model.
        model: An instance of the `YOLOv8` class containing the YOLOv8 model.

    Returns:
        None

    Raises:
        None
    """
    st.sidebar.markdown("### iPhone Camera Setup")
    st.sidebar.markdown("1. Install **'IP Webcam'** app on iPhone from App Store")
    st.sidebar.markdown("2. Open app and click 'Start Server'")
    st.sidebar.markdown("3. Note the IP address shown")
    st.sidebar.markdown("4. Enter the URL below")
    
    source_ip = st.sidebar.text_input("IP Camera URL", placeholder="http://192.168.1.X:8080/video")
    
    is_display_tracker, tracker = display_tracker_options(key_prefix="ip_camera")

    if st.sidebar.button('Detect Trash'):
        if not source_ip:
            st.sidebar.error("Please enter an IP camera URL")
            return
            
        try:
            vid_cap = cv2.VideoCapture(source_ip)
            st_frame = st.empty()
            stats_container = st.empty()  # Container for detection stats
            stop_button = st.button('Stop Detection', key='stop_ip_camera')
            
            while (vid_cap.isOpened() and not stop_button):
                success, image = vid_cap.read()
                if success:
                    _display_detected_frames(conf,
                                             model,
                                             st_frame,
                                             image,
                                             is_display_tracker,
                                             tracker,
                                             stats_container
                                             )
                else:
                    vid_cap.release()
                    break
        except Exception as e:
            st.sidebar.error("Error loading IP camera stream: " + str(e))
            st.sidebar.info("Make sure your iPhone and computer are on the same WiFi network")


#def play_rtsp_stream(conf, model):
    """
    Plays an rtsp stream. Detects Objects in real-time using the YOLOv8 object detection model.

    Parameters:
        conf: Confidence of YOLOv8 model.
        model: An instance of the `YOLOv8` class containing the YOLOv8 model.

    Returns:
        None

    Raises:
        None
    """
    source_rtsp = st.sidebar.text_input("rtsp stream url")
    is_display_tracker, tracker = display_tracker_options()
    if st.sidebar.button('Detect trash'):
        try:
            vid_cap = cv2.VideoCapture(source_rtsp)
            st_frame = st.empty()
            while (vid_cap.isOpened()):
                success, image = vid_cap.read()
                if success:
                    _display_detected_frames(conf,
                                             model,
                                             st_frame,
                                             image,
                                             is_display_tracker,
                                             tracker
                                             )
                else:
                    vid_cap.release()
                    break
        except Exception as e:
            st.sidebar.error("Error loading RTSP stream: " + str(e))


def play_webcam(conf, model):
    """
    Plays a webcam stream. Detects Objects in real-time using the YOLOv8 object detection model.

    Parameters:
        conf: Confidence of YOLOv8 model.
        model: An instance of the `YOLOv8` class containing the YOLOv8 model.

    Returns:
        None

    Raises:
        None
    """
    # Detect available cameras
    st.sidebar.markdown("### 📹 Camera Selection")
    available_cameras = get_available_cameras()
    
    if not available_cameras:
        st.sidebar.error("No cameras detected! Please check camera permissions.")
        st.sidebar.info("On Mac: Go to System Settings → Privacy & Security → Camera")
        return
    
    # Create camera selection dropdown
    camera_names = list(available_cameras.values())
    camera_indices = list(available_cameras.keys())
    
    st.sidebar.success(f"✅ Found {len(available_cameras)} camera(s)")
    st.sidebar.markdown("**Available Cameras:**")
    
    # Show camera list with helpful hints
    for idx, name in available_cameras.items():
        if idx == 0:
            st.sidebar.markdown(f"- 🖥️ {name} (Usually built-in)")
        else:
            st.sidebar.markdown(f"- 📱 {name} (Could be iPhone/External)")
    
    selected_camera_name = st.sidebar.selectbox(
        "Select Camera:",
        camera_names,
        key="webcam_camera_select"
    )
    
    # Get the index of selected camera
    selected_index = camera_indices[camera_names.index(selected_camera_name)]
    
    st.sidebar.info(f"Using: {selected_camera_name}")
    
    is_display_tracker, tracker = display_tracker_options(key_prefix="webcam")
    
    if st.sidebar.button('Detect Trash'):
        try:
            vid_cap = cv2.VideoCapture(selected_index)
            
            if not vid_cap.isOpened():
                st.sidebar.error(f"Failed to open camera {selected_index}")
                return
            
            st_frame = st.empty()
            stats_container = st.empty()  # Container for detection stats
            stop_button = st.button('Stop Detection', key='stop_webcam')
            
            while (vid_cap.isOpened() and not stop_button):
                success, image = vid_cap.read()
                if success:
                    _display_detected_frames(conf,
                                             model,
                                             st_frame,
                                             image,
                                             is_display_tracker,
                                             tracker,
                                             stats_container
                                             )
                else:
                    vid_cap.release()
                    break
                    
            vid_cap.release()
        except Exception as e:
            st.sidebar.error("Error loading video: " + str(e))


def play_stored_video(conf, model):
    """
    Plays a stored video file. Tracks and detects objects in real-time using the YOLOv8 object detection model.

    Parameters:
        conf: Confidence of YOLOv8 model.
        model: An instance of the `YOLOv8` class containing the YOLOv8 model.

    Returns:
        None

    Raises:
        None
    """
    source_vid = st.sidebar.selectbox(
        "Choose a video...", settings.VIDEOS_DICT.keys())

    is_display_tracker, tracker = display_tracker_options(key_prefix="stored_video")

    with open(settings.VIDEOS_DICT.get(source_vid), 'rb') as video_file:
        video_bytes = video_file.read()
    if video_bytes:
        st.video(video_bytes)

    if st.sidebar.button('Detect Video Trash'):
        try:
            vid_cap = cv2.VideoCapture(
                str(settings.VIDEOS_DICT.get(source_vid)))
            st_frame = st.empty()
            while (vid_cap.isOpened()):
                success, image = vid_cap.read()
                if success:
                    _display_detected_frames(conf,
                                             model,
                                             st_frame,
                                             image,
                                             is_display_tracker,
                                             tracker
                                             )
                else:
                    vid_cap.release()
                    break
        except Exception as e:
            st.sidebar.error("Error loading video: " + str(e))

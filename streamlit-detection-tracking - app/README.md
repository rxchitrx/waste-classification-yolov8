# 🗑️ Waste Classification using YOLOv8

A real-time waste classification application using YOLOv8 object detection model with Streamlit interface. Supports webcam, iPhone camera (via Continuity Camera), and IP camera streaming.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![YOLOv8](https://img.shields.io/badge/YOLOv8-latest-green.svg)

## ✨ Features

- 📸 **Multiple Input Sources:**
  - Static image upload
  - Built-in webcam
  - iPhone camera (via Continuity Camera)
  - IP camera streaming
  
- 🎯 **Real-time Detection:**
  - Live waste classification
  - Bounding box visualization
  - Confidence scores
  - Object tracking (ByteTrack/BotsSort)

- 🖥️ **User-Friendly Interface:**
  - Clean Streamlit web interface
  - Adjustable confidence threshold
  - Auto-detection of available cameras
  - Easy camera selection

## 🗑️ Detectable Waste Classes

The model is trained to detect **6 waste categories**:

1. 🥤 **Plastic** - Bottles, bags, containers
2. 🥫 **Metal** - Cans, foil, containers
3. 📄 **Paper** - Documents, newspapers, magazines
4. 🍾 **Glass** - Bottles, jars, containers
5. 📦 **Cardboard** - Boxes, packaging
6. 🍎 **Biodegradable** - Food waste, organic materials

The model was trained on **6,000+ images** from the Roboflow dataset, ensuring accurate classification across these categories.

## 📋 Requirements

- Python 3.8 or higher
- macOS, Windows, or Linux
- Webcam or iPhone (for live detection)

## 🚀 Quick Start

### 1. Clone or Extract the Project

If you received a zip file, extract it.

### 2. Run the Application

**Option A: Quick Start Script (Recommended)**
```bash
chmod +x run_app.sh
./run_app.sh
```

The script will:
- Create a virtual environment
- Install all dependencies
- Launch the application

**Option B: Manual Installation**
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

### 3. Open in Browser

The app will automatically open at `http://localhost:8501`

If it doesn't open automatically, manually navigate to the URL shown in the terminal.

## 📱 Using iPhone Camera

### Method 1: Continuity Camera (macOS Ventura+, No App Required)

1. **Prerequisites:**
   - macOS Ventura or later
   - Same Apple ID on Mac and iPhone
   - Bluetooth and WiFi enabled on both devices
   - Handoff enabled in System Settings

2. **Usage:**
   - Keep iPhone unlocked and nearby
   - In the app, select "Webcam" as source
   - Choose your iPhone from the camera dropdown
   - Click "Detect Trash"


## 🎮 How to Use

1. **Select Task:** Detection (default)

2. **Adjust Confidence:** Use the slider (25-100%)
   - Lower = More detections (less strict)
   - Higher = Fewer, more confident detections

3. **Choose Input Source:**
   - **Image:** Upload a static image
   - **Webcam:** Use built-in or iPhone camera
   - **IP Camera:** Stream from iPhone via app

4. **Configure Tracking (Optional):**
   - Enable "Display Tracker" for object tracking
   - Choose tracker: ByteTrack or BotSort

5. **Start Detection:** Click "Detect Trash"

## 📁 Project Structure

```
streamlit-detection-tracking - app/
├── app.py                  # Main Streamlit application
├── helper.py               # Helper functions for detection
├── settings.py             # Configuration settings
├── requirements.txt        # Python dependencies
├── run_app.sh             # Quick start script
├── README.md              # This file
├── IPHONE_SETUP.md        # Detailed iPhone setup guide
├── weights/               # Model weights
│   ├── best.pt           # Custom trained model (primary)
│   ├── yolov8n.pt        # YOLOv8 nano (fallback)
│   └── ...
└── images/               # Default images
    └── ...
```

## 🔧 Configuration

### Model Settings

Edit `settings.py` to change the detection model:

```python
DETECTION_MODEL = MODEL_DIR / 'best.pt'  # Your model here
```

Available models in `weights/`:
- `best.pt` - Custom trained waste classification model (default)
- `yolov8n.pt` - YOLOv8 nano (lightweight, fast)
- `yoloooo.pt` - Alternative custom model

### Camera Settings

The app automatically detects all available cameras. You can manually set the default in `settings.py`:

```python
WEBCAM_PATH = 0  # Default camera index
```

## 🐛 Troubleshooting

### Camera Not Working

**macOS Camera Permissions:**
```bash
# Grant camera access
System Settings → Privacy & Security → Camera → Enable for Terminal/Python
```

**iPhone Not Appearing:**
- Ensure same Apple ID on both devices
- Enable Bluetooth and WiFi
- Unlock iPhone and keep it nearby
- Enable Handoff in System Settings

### Model Loading Errors

If the model fails to load:
- Check that model files exist in `weights/` directory
- Ensure `.pt` files are valid PyTorch models (not `.pkl`)
- The app will automatically fall back to `yolov8n.pt`

### IP Camera Connection Issues

- Verify both devices are on the same WiFi network
- Check firewall settings
- Try with and without `/video` suffix in URL
- Restart the streaming app on iPhone

## 📦 Dependencies

- `streamlit` - Web interface
- `opencv-python` - Video/image processing
- `ultralytics` - YOLOv8 implementation
- `torch` - PyTorch for model inference
- `Pillow` - Image handling
- `numpy` - Numerical operations

See `requirements.txt` for specific versions.

## 🎯 Tips for Best Detection

- ✅ Use good lighting conditions
- ✅ Hold items 1-2 feet from camera
- ✅ Plain backgrounds work best
- ✅ Try different angles if detection fails
- ✅ Adjust confidence threshold based on results

## 📸 Screenshots

The app interface includes:
- Left sidebar: Model configuration and source selection
- Main area: Live video feed with detection overlays
- Bounding boxes: Color-coded by waste type
- Labels: Show detected class and confidence score

## 🔄 Updating

To update dependencies:
```bash
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

## 📄 License

This project uses YOLOv8 from Ultralytics. Please refer to their license for commercial use.

## 🤝 Contributing

To customize or improve:
1. Modify `app.py` for UI changes
2. Edit `helper.py` for detection logic
3. Train custom models and place in `weights/`
4. Update `settings.py` for configuration

## 💡 Additional Resources

- [YOLOv8 Documentation](https://docs.ultralytics.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [iPhone Setup Guide](IPHONE_SETUP.md)

## 📧 Support

For issues or questions about setup, refer to:
- `IPHONE_SETUP.md` for detailed iPhone camera setup
- Terminal output for error messages
- Streamlit sidebar for real-time status updates

---

**Made with ❤️ using YOLOv8 and Streamlit**

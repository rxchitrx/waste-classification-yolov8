# 📱 iPhone Camera Setup for Waste Classification

This guide will help you set up live waste classification using your iPhone camera with this YOLOv8 Streamlit app.

## Prerequisites

- Mac computer and iPhone on the **same WiFi network**
- Python 3.8 or higher installed on your Mac
- An iPhone with camera access

## Installation Steps

### 1. Install Python Dependencies

Navigate to the app directory and install required packages:

```bash
cd "/Users/rachit/Code/envel/Waste-Classification-using-YOLOv8/streamlit-detection-tracking - app"
pip install -r requirements.txt
```

### 2. Install iPhone Streaming App

You have two options for streaming your iPhone camera:

#### Option A: IP Webcam (Recommended)
1. Install **"IP Webcam"** or similar app from the App Store
2. Open the app on your iPhone
3. Tap "Start Server" or similar button
4. Note the IP address displayed (e.g., `http://192.168.1.100:8080`)

#### Option B: Use Built-in Continuity Camera (macOS Ventura+)
If you have macOS Ventura or later, you can use your iPhone as a webcam directly:
1. Make sure both devices are signed into the same Apple ID
2. Enable Bluetooth and WiFi on both devices
3. Your iPhone will automatically appear as a camera option

## Running the App

### 1. Start the Streamlit App

```bash
cd "/Users/rachit/Code/envel/Waste-Classification-using-YOLOv8/streamlit-detection-tracking - app"
streamlit run app.py
```

### 2. Configure the App

Once the app opens in your browser:

1. In the sidebar, under "Select Source", choose:
   - **"Webcam"** - if using Mac's built-in camera or Continuity Camera
   - **"IP Camera"** - if using an IP streaming app

2. If using **IP Camera**:
   - Enter the full URL from your iPhone app (e.g., `http://192.168.1.100:8080/video`)
   - Make sure to append `/video` to the URL

3. Adjust the **Model Confidence** slider (25-100%)

4. Click **"Detect Trash"** to start live classification

## Troubleshooting

### iPhone camera not connecting

- ✅ Verify both devices are on the same WiFi network
- ✅ Check firewall settings on your Mac
- ✅ Try restarting the streaming app on your iPhone
- ✅ Ensure the IP address is correct and accessible

### App crashes or model not loading

- ✅ Make sure the model file exists in the `weights/` directory
- ✅ Check that you have enough RAM (models can be memory-intensive)
- ✅ Try using the default `yolov8n.pt` model if custom models fail

### Poor detection quality

- ✅ Increase the confidence threshold in the sidebar
- ✅ Ensure good lighting when using the camera
- ✅ Hold the camera steady and at a reasonable distance from waste items

## Supported iPhone Apps

Popular apps that work well for streaming:

1. **IP Webcam** (Free) - Simple and reliable
2. **EpocCam** (Free/Paid) - High quality, direct webcam integration
3. **iVCam** (Free) - Works as a virtual webcam

## Camera URL Formats

Different apps use different URL formats:

- IP Webcam: `http://[IP]:8080/video`
- Generic RTSP: `rtsp://[IP]:8554/live`
- HTTP MJPEG: `http://[IP]:8080/mjpeg`

## Tips for Best Results

- 🎯 Hold items 1-2 feet from the camera
- 💡 Use good lighting conditions
- 📷 Keep the camera steady
- 🎨 Plain backgrounds work best
- 🔄 Try different angles if detection fails

## Model Information

The app uses YOLOv8 for real-time waste classification. The model has been trained to detect various types of waste materials.

Default models available:
- `yolov8n.pt` - Fastest, good for real-time
- `yolov8 (1).pkl` - Custom trained model
- `yoloooo.pt` - Alternative custom model

## Next Steps

Once everything is working:
- Experiment with different confidence levels
- Try the tracker feature for better object tracking
- Test with various waste items to see classification accuracy

## Support

If you encounter issues:
1. Check the terminal where Streamlit is running for error messages
2. Verify all dependencies are installed correctly
3. Test with the default image first before trying live camera

Happy classifying! 🗑️♻️

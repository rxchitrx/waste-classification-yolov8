# 🗑️ Waste Classification using YOLOv8

An AI-powered waste classification system that uses YOLOv8 for real-time detection and classification of waste materials. This project helps automate waste sorting by identifying and categorizing waste into six distinct categories, promoting efficient recycling and sustainable waste management.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-8.0%2B-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🎯 Project Overview

This project leverages computer vision and deep learning to classify waste materials into six categories:

| Category | Emoji | Description |
|----------|:-----:|-------------|
| **Plastic** | 🥤 | Plastic bottles, containers, packaging |
| **Metal** | 🥫 | Aluminum cans, tin cans, metal containers |
| **Paper** | 📄 | Newspapers, cardboard, paper products |
| **Glass** | 🍾 | Glass bottles, jars, glass containers |
| **Cardboard** | 📦 | Cardboard boxes, packaging materials |
| **Biodegradable** | 🍎 | Food waste, organic materials |

## ✨ Features

- **Real-time Detection**: Live webcam feed analysis for instant waste classification
- **Image Upload**: Upload images for batch processing and analysis
- **IP Camera Support**: Stream from iPhone or external cameras
- **Confidence Threshold**: Adjustable detection sensitivity
- **Detection Statistics**: Detailed summary of detected objects with confidence scores
- **User-Friendly Interface**: Clean Streamlit web application

## 📊 Model Performance

The YOLOv8 model was trained for 30 epochs on a dataset of 6,000+ annotated images:

| Metric | Score |
|--------|-------|
| **mAP@50** | 50.3% |
| **mAP@50-95** | 34.1% |
| **Precision** | 57.9% |
| **Recall** | 42.9% |

### Per-Class Performance

| Class | Precision | Recall | mAP@50 | mAP@50-95 |
|-------|-----------|--------|--------|-----------|
| Biodegradable | 79.7% | 46.7% | 61.3% | 34.7% |
| Cardboard | 77.3% | 45.5% | 57.9% | 42.4% |
| Glass | 84.2% | 65.6% | 76.6% | 55.2% |
| Metal | 71.2% | 52.8% | 62.0% | 40.9% |
| Paper | 2.4% | 3.3% | 3.7% | 3.6% |
| Plastic | 32.5% | 43.1% | 40.5% | 27.8% |

## 🖼️ Screenshots

### Web Application Interface
![App Interface](https://github.com/teamsmcorg/Waste-Classification-using-YOLOv8/assets/111586320/93573661-18ed-4bef-bd98-24e1c06112aa)

### Detection Results
![Detection Example](https://github.com/teamsmcorg/Waste-Classification-using-YOLOv8/assets/111586320/5c188324-638d-41d7-a95d-2f1fe9f86f88)

## 🛠️ Technology Stack

- **Deep Learning**: [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- **Web Framework**: [Streamlit](https://streamlit.io/)
- **Computer Vision**: OpenCV
- **Programming Language**: Python 3.8+
- **Dataset**: [Roboflow](https://roboflow.com/)

## 📁 Project Structure

```
Waste-Classification-using-YOLOv8/
├── waste_YOLOv8.ipynb              # Model training notebook
├── README.md                         # Project documentation
├── results/                          # Training results and visualizations
│   ├── 1.png - 10.png
├── streamlit-detection-tracking - app/
│   ├── app.py                        # Main Streamlit application
│   ├── helper.py                     # Helper functions for detection
│   ├── settings.py                   # Configuration settings
│   ├── requirements.txt              # Python dependencies
│   ├── weights/
│   │   ├── best.pt                   # Trained YOLOv8 model
│   │   ├── yolov8n.pt               # YOLOv8 nano baseline
│   ├── images/                       # Sample test images
│   └── venv/                         # Virtual environment (ignored)
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/rxchitrx/waste-classification-yolov8.git
   cd waste-classification-yolov8/streamlit-detection-tracking\ -\ app
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 📖 Usage

### Image Detection
1. Select "Image" from the sidebar
2. Upload an image (JPG, PNG, JPEG, BMP, WEBP)
3. Adjust confidence threshold as needed
4. Click "Detect Objects" to analyze

### Webcam Detection
1. Select "Webcam" from the sidebar
2. Choose your camera from the dropdown
3. Click "Detect Trash" to start real-time detection

### IP Camera (iPhone)
1. Install "IP Webcam" app on iPhone
2. Start the server and note the IP address
3. Enter the URL in the format: `http://192.168.1.X:8080/video`
4. Click "Detect Trash" to begin streaming

## 🧠 Model Training

The model was trained using Google Colab with GPU acceleration. To train your own model:

1. Open `waste_YOLOv8.ipynb` in Google Colab
2. Enable GPU runtime (Runtime → Change runtime type → GPU)
3. Run all cells to:
   - Install dependencies
   - Download dataset from Roboflow
   - Train the YOLOv8 model
   - Export the trained weights

### Training Configuration
```python
!yolo task=detect mode=train model=yolov8s.pt data={dataset.location}/data.yaml epochs=30 imgsz=800
```

## 📈 Training Results

The training process produced the following outputs:
- `best.pt` - Best performing model weights
- `last.pt` - Final epoch weights
- Confusion matrices
- F1, Precision, and Recall curves
- PR curves for each class

## 🔧 Configuration

Key settings can be modified in `settings.py`:

```python
DETECTION_MODEL = MODEL_DIR / 'best.pt'  # Path to trained model
DEFAULT_IMAGE = IMAGES_DIR / 'def.jfif'  # Default test image
SOURCES_LIST = [IMAGE, WEBCAM, IP_CAMERA]  # Available input sources
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ultralytics](https://ultralytics.com/) for the YOLOv8 framework
- [Roboflow](https://roboflow.com/) for the annotated dataset
- [Streamlit](https://streamlit.io/) for the web framework

## 📧 Contact

For questions or feedback, please open an issue on this repository.

---

⭐ If you found this project helpful, please consider giving it a star!

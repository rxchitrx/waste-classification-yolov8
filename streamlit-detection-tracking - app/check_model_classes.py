#!/usr/bin/env python3
"""
Script to check and display the classes that the YOLOv8 model can detect.
"""

from ultralytics import YOLO
from pathlib import Path

def check_model_classes(model_path):
    """
    Load the model and display its classes.
    
    Args:
        model_path: Path to the model file
    """
    try:
        print(f"\n🔍 Loading model from: {model_path}")
        model = YOLO(str(model_path))
        
        # Get class names
        class_names = model.names
        
        print(f"\n✅ Model loaded successfully!")
        print(f"\n📊 Total Classes: {len(class_names)}")
        print("\n🗑️  Waste Categories Detected:\n")
        print("=" * 50)
        
        # Display classes with emojis
        emojis = {
            'plastic': '🥤',
            'metal': '🥫',
            'paper': '📄',
            'glass': '🍾',
            'cardboard': '📦',
            'biodegradable': '🍎'
        }
        
        for idx, name in class_names.items():
            emoji = emojis.get(name.lower(), '🗑️')
            print(f"  {idx}. {emoji} {name.upper()}")
        
        print("=" * 50)
        print("\n💡 The model can detect these waste types in real-time!")
        
        return class_names
        
    except Exception as e:
        print(f"\n❌ Error loading model: {str(e)}")
        return None

if __name__ == "__main__":
    # Path to your model
    model_path = Path("weights/best.pt")
    
    if not model_path.exists():
        print(f"\n❌ Model not found at: {model_path}")
        print("Available models:")
        weights_dir = Path("weights")
        if weights_dir.exists():
            for model_file in weights_dir.glob("*.pt"):
                print(f"  - {model_file.name}")
    else:
        check_model_classes(model_path)

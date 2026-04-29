#!/bin/bash

# Quick start script for Waste Classification App
echo "🗑️  Starting Waste Classification App..."
echo ""

# Check if we're in the correct directory
if [ ! -f "app.py" ]; then
    echo "Error: Please run this script from the app directory"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install/update requirements
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt

# Start Streamlit app
echo ""
echo "🚀 Launching app..."
echo "📱 Make sure your iPhone and Mac are on the same WiFi network!"
echo ""
streamlit run app.py

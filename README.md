# AgriGuard AI - Potato Disease Classification

## Short Description
AgriGuard AI is a web-based deep learning application that helps detect potato leaf diseases from uploaded images or live webcam feed. It classifies leaves as **Early Blight**, **Late Blight**, or **Healthy**, and also highlights the suspected infected area using GradCAM visualization.

## Overview
This project combines **Convolutional Neural Networks (CNN)** with a Flask web application to provide an easy-to-use disease diagnosis tool for farmers, students, and researchers. The system not only predicts the disease but also shows confidence scores, severity estimates, and treatment recommendations.

## Features
- Upload a potato leaf image for instant classification
- Use the webcam for real-time disease detection
- View AI-generated heatmaps to understand model focus areas
- See confidence scores for each prediction
- Get basic treatment suggestions for detected diseases

## Technologies Used
- Python
- TensorFlow / Keras
- Flask
- OpenCV
- NumPy
- HTML / CSS / Bootstrap

## How It Works
1. The user uploads an image or allows webcam access.
2. The image is preprocessed and passed through the trained CNN model.
3. The model predicts whether the leaf is healthy or affected by disease.
4. GradCAM highlights the important parts of the image.
5. The result is shown on the web interface along with treatment guidance.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Potato-Disease-Classification-using-CNN.git
   cd Potato-Disease-Classification-using-CNN
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and go to:
   ```bash
   http://127.0.0.1:5000
   ```

## Project Structure
- `app.py` - Flask backend and prediction logic
- `gradcam.py` - GradCAM visualization utilities
- `treatments.py` - Disease treatment recommendations
- `model.h5` - Trained CNN model
- `templates/` - HTML frontend files
- `static/` - Uploaded images and generated outputs

## Notes
- The model is designed for potato leaf disease classification.
- For best results, use clear leaf images with good lighting.
- Webcam mode requires camera access on your device.

## Future Improvements
- Improve model accuracy with more datasets
- Add mobile-friendly enhancements
- Support more plant diseases
- Deploy the app online for public access

## License
This project is for educational and research purposes.

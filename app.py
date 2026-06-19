from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
# Force TensorFlow to use CPU only to avoid CUDA errors
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf
import numpy as np
import cv2
from gradcam import make_gradcam_heatmap, create_gradcam_overlay, calculate_severity
from treatments import get_treatment_recommendations

# Configure TensorFlow to use CPU and limit memory
tf.config.set_visible_devices([], 'GPU')

app = Flask(__name__)

# Load the model
model = tf.keras.models.load_model('model.h5', compile=False)
class_names = ['Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy']
BATCH_SIZE = 32
IMAGE_SIZE = 255  # Fixed: Model was trained with 255x255 images, not 256x256
CHANNEL = 3
EPOCHS = 20


# Function to preprocess and predict
def predict(img, img_path, filename):
    try:
        print("Pre-processing image...")
        # Resize to 255x255 to match training
        img = img.resize((255, 255))
        img_array = tf.keras.preprocessing.image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        # Normalize if needed (model was trained with values 0-255)
        print(f"Image shape: {img_array.shape}")

        print("Predicting...")
        # Use numpy for prediction to avoid TF issues
        predictions = model(img_array, training=False).numpy()
        print("Prediction done.")
        
        predicted_class_idx = np.argmax(predictions[0])
        predicted_class = class_names[predicted_class_idx]
        confidence = round(100 * (np.max(predictions[0])), 2)
        print(f"Predicted: {predicted_class} with {confidence}% confidence")
        
        # Generate GradCAM heatmap
        heatmap_path = None
        severity_info = None
        try:
            print("Generating GradCAM heatmap...")
            # Use the last convolutional layer (conv2d_5 as discovered)
            last_conv_layer = 'conv2d_5'
            heatmap = make_gradcam_heatmap(img_array, model, last_conv_layer, predicted_class_idx)
            
            # Calculate severity
            if predicted_class != 'Potato___healthy':
                score, label, color = calculate_severity(heatmap)
                severity_info = {"score": score, "label": label, "color": color}
            else:
                severity_info = {"score": 0, "label": "Healthy", "color": "success"}
            
            # Create overlay image
            overlay = create_gradcam_overlay(img_path, heatmap, alpha=0.4)
            
            # Save heatmap overlay
            heatmap_filename = 'gradcam_' + filename
            heatmap_path = os.path.join('static', heatmap_filename)
            cv2.imwrite(heatmap_path, overlay)
            print(f"GradCAM heatmap saved to {heatmap_path}")
        except Exception as gradcam_error:
            print(f"GradCAM generation failed (non-critical): {gradcam_error}")
            import traceback
            traceback.print_exc()
        
        return predicted_class, confidence, heatmap_path, severity_info
    except Exception as e:
        print(f"Prediction error: {e}")
        import traceback
        traceback.print_exc()
        return "Error", 0.0, None, None

# Route to the home page
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            return render_template('index.html', message='No file part')

        file = request.files['file']  # Corrected line

        # If the user does not select a file, browser submits an empty file without a filename
        if file.filename == '':
            return render_template('index.html', message='No selected file')

        # If the file is allowed and has an allowed extension
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join('static', filename)
            file.save(filepath)

            # Read the image
            img = tf.keras.preprocessing.image.load_img(filepath, target_size=(IMAGE_SIZE, IMAGE_SIZE))

            # Predict using the loaded model
            predicted_class, confidence, heatmap_path, severity_info = predict(img, filepath, filename)
            
            # Get treatment recommendations
            treatment_info = get_treatment_recommendations(predicted_class)

            # Render the template with the uploaded image, actual and predicted labels, confidence, and GradCAM heatmap
            return render_template('index.html', 
                                 image_path=filepath, 
                                 actual_label=predicted_class, 
                                 predicted_label=predicted_class, 
                                 confidence=confidence,
                                 gradcam_path=heatmap_path,
                                 treatment=treatment_info,
                                 severity=severity_info)

    return render_template('index.html', message='Upload an image')

# Function to check if the file has an allowed extension
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg'}


# ===== WEBCAM DETECTION FUNCTIONALITY =====

# Global variable to store latest prediction for webcam mode
latest_prediction = {"class": "Ready...", "confidence": 0, "heatmap": None}

@app.route('/webcam')
def webcam():
    """Render the webcam detection page"""
    return render_template('webcam.html')


def process_frame_for_prediction(frame):
  
    global latest_prediction
    
    try:
        # Resize frame for model input
        frame_resized = cv2.resize(frame, (IMAGE_SIZE, IMAGE_SIZE))
        
        # Convert BGR to RGB for model
        frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
        
        # Prepare for model
        img_array = np.expand_dims(frame_rgb, axis=0).astype('float32')
        
        # Get prediction
        preds = model(img_array, training=False).numpy()
        predicted_class_idx = np.argmax(preds[0])
        predicted_class = class_names[predicted_class_idx]
        confidence = round(100 * np.max(preds[0]), 2)
        
        # Generate CAM heatmap
        try:
            heatmap = make_gradcam_heatmap(img_array, model, 'conv2d_5', predicted_class_idx)
            latest_prediction["heatmap"] = heatmap
        except Exception as e:
            print(f"CAM generation error: {e}")
            heatmap = latest_prediction.get("heatmap")
        
        # Update latest prediction
        latest_prediction["class"] = predicted_class
        latest_prediction["confidence"] = confidence
        
        # Overlay CAM on original frame
        if heatmap is not None:
            frame = overlay_cam_on_frame(frame, heatmap)
        
        # Add prediction text overlay
        frame = add_prediction_overlay(frame, predicted_class, confidence)
        
    except Exception as e:
        print(f"Frame processing error: {e}")
        # Add error message to frame
        cv2.putText(frame, "Processing...", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    
    return frame


def overlay_cam_on_frame(frame, heatmap, alpha=0.3):
 
    # Resize heatmap to frame size
    h, w = frame.shape[:2]
    heatmap_resized = cv2.resize(heatmap, (w, h))
    
    # Convert to uint8 and apply colormap
    heatmap_uint8 = np.uint8(255 * heatmap_resized)
    heatmap_colored = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
    
    # Blend with original frame
    overlay = cv2.addWeighted(frame, 1 - alpha, heatmap_colored, alpha, 0)
    
    return overlay


def add_prediction_overlay(frame, prediction, confidence):
   
    # Prepare text
    class_short = prediction.replace('Potato___', '').replace('_', ' ')
    text = f"{class_short}: {confidence}%"
    
    # Choose color based on confidence
    if confidence > 80:
        color = (0, 255, 0)  # Green
    elif confidence > 50:
        color = (0, 255, 255)  # Yellow
    else:
        color = (0, 0, 255)  # Red
    
    # Add semi-transparent background for text
    overlay = frame.copy()
    cv2.rectangle(overlay, (5, 5), (400, 70), (0, 0, 0), -1)
    frame = cv2.addWeighted(frame, 0.7, overlay, 0.3, 0)
    
    # Add text
    cv2.putText(frame, text, (10, 35),
               cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    
    # Add CAM indicator
    cv2.putText(frame, "CAM: Active", (10, 60),
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    return frame


def generate_frames():
   
    camera = cv2.VideoCapture(0)
    
    # Set camera properties for better performance
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    camera.set(cv2.CAP_PROP_FPS, 30)
    
    frame_count = 0
    
    try:
        while True:
            success, frame = camera.read()
            
            if not success:
                print("Failed to grab frame")
                break
            
            # Process every 3rd frame for prediction (performance optimization)
            if frame_count % 3 == 0:
                frame = process_frame_for_prediction(frame)
            
            # Encode frame as JPEG
            ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
            
            if not ret:
                continue
            
            frame_bytes = buffer.tobytes()
            
            # Yield frame in multipart format
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
            
            frame_count += 1
            
    finally:
        camera.release()
        print("Camera released")


@app.route('/video_feed')
def video_feed():
    """
    Video streaming route
    Returns MJPEG stream
    """
    from flask import Response
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    app.run(debug=False)

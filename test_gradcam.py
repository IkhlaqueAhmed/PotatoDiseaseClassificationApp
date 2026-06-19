"""
Test script to verify GradCAM generation works correctly
"""
import os
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

import tensorflow as tf
import numpy as np
from gradcam import make_gradcam_heatmap, create_gradcam_overlay
import cv2

# Load model
print("Loading model...")
model = tf.keras.models.load_model('model.h5', compile=False)
class_names = ['Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy']

# Test image path
test_image_path = 'static/test_image.jpg'
if not os.path.exists(test_image_path):
    test_image_path = 'test_image.jpg'

print(f"Testing with image: {test_image_path}")

# Load and preprocess image
img = tf.keras.preprocessing.image.load_img(test_image_path, target_size=(255, 255))
img_array = tf.keras.preprocessing.image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)

# Make prediction
print("Making prediction...")
predictions = model(img_array, training=False).numpy()
predicted_class_idx = np.argmax(predictions[0])
predicted_class = class_names[predicted_class_idx]
confidence = round(100 * np.max(predictions[0]), 2)
print(f"✓ Predicted: {predicted_class} with {confidence}% confidence")

# Generate GradCAM
print("Generating GradCAM heatmap...")
heatmap = make_gradcam_heatmap(img_array, model, 'conv2d_5', predicted_class_idx)
print(f"✓ Heatmap shape: {heatmap.shape}, min: {heatmap.min():.3f}, max: {heatmap.max():.3f}")

# Create overlay
print("Creating overlay...")
overlay = create_gradcam_overlay(test_image_path, heatmap, alpha=0.4)
print(f"✓ Overlay shape: {overlay.shape}")

# Save result
output_path = 'static/test_gradcam_output.jpg'
cv2.imwrite(output_path, overlay)
print(f"✓ GradCAM overlay saved to: {output_path}")

print("\n🎉 GradCAM test PASSED! All components working correctly.")

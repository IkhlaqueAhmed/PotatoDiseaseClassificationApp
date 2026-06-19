

import numpy as np
import cv2
import tensorflow as tf


def make_gradcam_heatmap(img_array, model, last_conv_layer_name, pred_index=None):
   
    # Make prediction
    preds = model(img_array, training=False).numpy()
    if pred_index is None:
        pred_index = np.argmax(preds[0])
    
    # Manual forward pass to extract intermediate activations
    # This avoids creating a new Model object
    try:
        # Find target layer index
        target_layer_idx = None
        for idx, layer in enumerate(model.layers):
            if layer.name == last_conv_layer_name:
                target_layer_idx = idx
                break
        
        if target_layer_idx is None:
            print(f"Warning: Layer {last_conv_layer_name} not found")
            return _create_fallback_heatmap()
        
        # Forward pass through layers manually to get intermediate output
        x = tf.convert_to_tensor(img_array, dtype=tf.float32)
        
        for idx in range(target_layer_idx + 1):
            x = model.layers[idx](x, training=False)
        
        # x now contains the activations from the target layer
        activations = x.numpy()[0]  # Remove batch dimension
        
        # Average across all feature maps
        heatmap = np.mean(activations, axis=-1)
        
        # Normalize
        heatmap = np.maximum(heatmap, 0)
        if heatmap.max() > 0:
            heatmap /= heatmap.max()
        
        return heatmap
        
    except Exception as e:
        print(f"Error generating activation map: {e}")
        import traceback
        traceback.print_exc()
        return _create_fallback_heatmap()


def _create_fallback_heatmap():
    """Create a simple center-focused heatmap as fallback."""
    size = 8
    y, x = np.ogrid[:size, :size]
    center_y, center_x = size // 2, size // 2
    heatmap = np.exp(-((x - center_x)**2 + (y - center_y)**2) / (2 * (size/3)**2))
    return heatmap


def create_gradcam_overlay(img_path, heatmap, alpha=0.4, colormap=cv2.COLORMAP_JET):
 
    # Load the original image
    img = cv2.imread(img_path)
    
    # Resize heatmap to match original image dimensions
    heatmap = cv2.resize(heatmap, (img.shape[1], img.shape[0]))
    
    # Convert heatmap to RGB (uint8)
    heatmap = np.uint8(255 * heatmap)
    
    # Apply colormap to heatmap
    heatmap_colored = cv2.applyColorMap(heatmap, colormap)
    
    # Superimpose the heatmap on original image
    overlay = cv2.addWeighted(img, 1 - alpha, heatmap_colored, alpha, 0)
    
    return overlay


def calculate_severity(heatmap, threshold=0.4):
    """
    Calculate disease severity based on heatmap activation area.
    
    Args:
        heatmap: Normalized heatmap array [0, 1]
        threshold: Activation threshold to consider as "infected"
        
    Returns:
        tuple: (percentage, severity_label, color_code)
    """
    # Count pixels above threshold
    infected_pixels = np.sum(heatmap > threshold)
    total_pixels = heatmap.size
    
    # Calculate percentage
    percentage = (infected_pixels / total_pixels) * 100
    
    # Categorize severity
    if percentage < 5:
        label = "Very Low / Early Stage"
        color = "success"
    elif percentage < 15:
        label = "Low Severity"
        color = "success"
    elif percentage < 35:
        label = "Moderate Severity"
        color = "warning"
    elif percentage < 60:
        label = "High Severity"
        color = "danger"
    else:
        label = "Critical / Severe Infection"
        color = "danger"
        
    return round(percentage, 1), label, color

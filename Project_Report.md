The University of Faisalabad
Department of Computer Science 
Course: Machine Learning 

Potato Disease Classification System using CNN

Submitted By
Group 6
Ikhlaque Ahmed (Group Leader)
[Member Name 2] — [ID]
[Member Name 3] — [ID]
[Member Name 4] — [ID]
[Member Name 5] — [ID]

Submitted To
[Instructor Name]
Department of Computer Science

Date of Submission
2025-12-23

Executive Summary
This project presents a real-time Potato Disease Classification system based on a custom Convolutional Neural Network (CNN). The system utilizes live webcam input or static image uploads to detect and classify potato leaves into three categories: Early Blight, Late Blight, and Healthy, with high accuracy (97.92% validation accuracy, 94.92% test accuracy).
By combining deep learning for classification with GradCAM (Gradient-weighted Class Activation Mapping) for explainability, the system provides not just predictions but also visual evidence of the disease location and severity estimation. The project demonstrates the feasibility of computer vision in smart agriculture for automated disease monitoring and treatment recommendation.

Introduction
Plant diseases are a major threat to global food security, with potato diseases like Late Blight and Early Blight causing significant yield losses. Traditional methods of disease identification rely on manual inspection by experts, which is time-consuming, expensive, and often unavailable to small-scale farmers.
With the emergence of deep learning, Convolutional Neural Networks (CNNs) have proven highly effective in image recognition tasks. This project leverages a CNN trained on the PlantVillage dataset to automate the detection process.
This project implements a complete web-based detection pipeline that captures images (via upload or webcam), processes them using the trained model, classifies the disease, and displays annotated results with confidence scores, severity analysis, and treatment suggestions.

Literature Review
Traditional Approaches
Early methods for plant disease detection relied on digital image processing techniques and machine learning algorithms like Support Vector Machines (SVM) and K-Nearest Neighbors (KNN) using handcrafted features (color, texture, shape). These methods often struggled with varying lighting conditions and complex backgrounds.
Deep Learning Approaches
The advent of CNNs marked a significant breakthrough. Architectures like AlexNet, VGG16, and ResNet have been widely applied to plant pathology. Transfer learning has also been popular for datasets with limited images.
Current Project Approach
This project utilizes a custom Sequential CNN architecture designed specifically for the potato disease dataset. It balances accuracy with computational efficiency, allowing for real-time inference on standard CPU hardware without the need for heavy GPUs. Additionally, it integrates GradCAM visualization to enhance trust by showing "where the model is looking."

System Architecture
Hardware Requirements
Standard PC/Laptop (Intel/AMD Processor), minimum 4-8 GB RAM, and a standard Webcam. (System is optimized for CPU inference).
Software Requirements
Python 3.8+, TensorFlow/Keras (Deep Learning Framework), Flask (Web Backend), OpenCV (Image Processing), NumPy.
System Design Overview
The system follows a client-server architecture. The user interacts via a web interface (HTML/CSS) to upload images or stream video. The Flask backend processes these inputs using the pre-trained CNN model (`model.h5`). The backend uses OpenCV for image preprocessing and GradCAM generation, returning the prediction, confidence, and visual heatmap to the frontend.

Algorithm: Potato Disease Classification Pipeline
    1. Initialize the Flask application and load the pre-trained CNN model weights

    2. Input Acquisition: Receive image file or capture video frame from webcam

    3. Preprocessing: Resize image to 255x255 pixels, convert to RGB, and batch normalization

    4. Model Inference: Pass input through the CNN to obtain class probabilities

    5. Classification: Determine predicted class (Early Blight, Late Blight, Healthy) and confidence score

    6. Explanation (GradCAM): Generate heatmap overlay to identify disease regions

    7. Analysis: Calculate severity score and fetch treatment recommendations

    8. Display: Render annotated image with bounding/overlay information and labels

    9. Termination: Stop webcam stream or reset on user command


Conclusion
This project successfully implements an intelligent Potato Disease Classification system using a custom CNN model, demonstrating the effectiveness of deep learning in precision agriculture. The system achieves robust detection of potato leaf diseases, offering real-time performance and valuable features like severity estimation and treatment advice.
The modular design allows for future enhancements such as expanding to other crop diseases, integrating a mobile application interface, or deploying to edge devices for field usage. Overall, this project highlights the potential of AI tools to assist farmers in early disease diagnosis and crop protection.

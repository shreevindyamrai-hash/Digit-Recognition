# Handwritten Digit Recognition System

## Project Overview

The Handwritten Digit Recognition System is a machine learning project that identifies handwritten digits from input images using a Convolutional Neural Network (CNN).

The model is trained using the MNIST dataset and extended with a custom-created dataset. A Flask-based web application provides an interface for submitting digit images and viewing the recognition results.

## Features

- Handwritten digit recognition using a CNN model.
- Model training using the MNIST dataset.
- Extension with a custom-created handwritten digit dataset.
- Image preprocessing before prediction.
- Flask-based web interface for digit recognition.
- Displays the model's prediction results.

## Technologies Used

- **Programming Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Numerical Processing:** NumPy
- **Image Processing:** Pillow (PIL)
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Dataset:** MNIST

## Dataset

The project uses the MNIST handwritten digit dataset, which contains images representing digits from 0 to 9.

The model is also extended using a custom-created dataset to explore recognition beyond the standard MNIST samples.

## Model

A Convolutional Neural Network (CNN) is used to learn patterns and features from handwritten digit images.

The model was trained and evaluated using the MNIST dataset, achieving approximately **98% accuracy**.

## How It Works

1. The user submits a handwritten digit image through the web interface.
2. The image is processed into a format suitable for the trained model.
3. The CNN model analyzes the image.
4. The application displays the predicted digit.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shreevindyamrai-hash/Digit-Recognition.git
```

### 2. Navigate to the project directory

```bash
cd Digit-Recognition
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the application

Open the local URL displayed in the terminal in your web browser.

## Project Repository

[Handwritten Digit Recognition – GitHub](https://github.com/shreevindyamrai-hash/Digit-Recognition)

## Future Improvements

- Improve recognition for different handwriting styles.
- Enhance image preprocessing.
- Explore recognition of multiple digits in a single image.
- Deploy the application for online access.

# KNN Classifier Prediction App 🤖

A machine learning web application built with Streamlit that uses a K-Nearest Neighbors (KNN) classifier to make predictions based on 10 input features.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Model Information](#model-information)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This web application provides an interactive interface for making predictions using a pre-trained K-Nearest Neighbors (KNN) machine learning model. Users can input 10 feature values through an intuitive web interface and receive real-time predictions.

## ✨ Features

- 🌐 **Interactive Web Interface**: User-friendly Streamlit interface for easy interaction
- 🔢 **10 Feature Input**: Supports predictions based on 10 numerical features
- ⚡ **Real-time Predictions**: Instant classification results upon clicking the predict button
- 📊 **Pre-trained Model**: Uses a serialized KNN classifier model (`model.pkl`)
- 🎨 **Clean UI**: Simple and intuitive design for seamless user experience

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/aanya70/ML-Algorithm-streamlit.git
   cd ML-Algorithm-streamlit
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Run the Streamlit application**
   ```bash
   streamlit run app.py
   ```

2. **Access the application**
   - The app will automatically open in your default web browser
   - If not, navigate to `http://localhost:8501`

3. **Make predictions**
   - Enter values for all 10 features in the input fields
   - Click the "Predict" button
   - View the predicted class in the success message

## 📁 Project Structure

```
ML-Algorithm-streamlit/
│
├── app.py              # Main Streamlit application
├── model.pkl           # Pre-trained KNN classifier model
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── LICENSE            # License information
```

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)**: Web application framework
- **[scikit-learn](https://scikit-learn.org/)**: Machine learning library (KNN classifier)
- **[NumPy](https://numpy.org/)**: Numerical computing library
- **[Pandas](https://pandas.pydata.org/)**: Data manipulation library
- **[Pickle](https://docs.python.org/3/library/pickle.html)**: Model serialization

## 🧠 Model Information

- **Algorithm**: K-Nearest Neighbors (KNN) Classifier
- **Input Features**: 10 numerical features
- **Output**: Predicted class label
- **Model File**: `model.pkl` (pre-trained and serialized)

### Training the Model

If you need to retrain the model with your own data:

```python
from sklearn.neighbors import KNeighborsClassifier
import pickle

# Train your model
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

# Save the model
with open('model.pkl', 'wb') as file:
    pickle.dump(knn, file)
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit your changes (`git commit -am 'Add new feature'`)
5. Push to the branch (`git push origin feature/improvement`)
6. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**aanya70**

- GitHub: [@aanya70](https://github.com/aanya70)
- Repository: [ML-Algorithm-streamlit](https://github.com/aanya70/ML-Algorithm-streamlit)

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Machine learning powered by [scikit-learn](https://scikit-learn.org/)

## 📧 Contact

For questions or feedback, please open an issue in the GitHub repository.

---

⭐ If you found this project helpful, please consider giving it a star!

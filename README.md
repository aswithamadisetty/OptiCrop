# 🌱 OptiCrop: Smart Agricultural Production Optimization Engine

<div align="center">

### AI-Powered Crop Recommendation System using Machine Learning

**Python • Flask • Random Forest • Scikit-learn • HTML • CSS • Bootstrap**

</div>

---

## 📖 Project Overview

**OptiCrop: Smart Agricultural Production Optimization Engine** is a Machine Learning-based web application that recommends the most suitable crop based on soil nutrients and environmental conditions.

The application analyzes important agricultural parameters such as **Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, pH, and Rainfall** to provide intelligent crop recommendations. It aims to assist farmers, agricultural researchers, and students in making informed crop selection decisions, thereby improving productivity and promoting sustainable farming practices.

The project integrates a **Random Forest Machine Learning model** with a **Flask web application** to provide real-time crop recommendations through an interactive and user-friendly interface.

---

# ✨ Features

* 🌾 AI-powered crop recommendation
* 🌱 Predicts the most suitable crop based on soil and environmental conditions
* 📊 Machine Learning model using Random Forest Classifier
* 📈 High prediction accuracy (**99.32%**)
* 🌐 Responsive Flask web application
* 💻 Simple and user-friendly interface
* 📄 Complete project documentation
* 🚀 Real-time prediction

---

# 🛠 Technology Stack

### Programming Language

* Python

### Machine Learning

* Scikit-learn
* Random Forest Classifier

### Backend

* Flask

### Frontend

* HTML5
* CSS3
* Bootstrap

### Data Processing

* Pandas
* NumPy

### Model Serialization

* Pickle

### Development Tools

* Jupyter Notebook
* Visual Studio Code
* Git
* GitHub

---

# 📂 Project Structure

```text
OptiCrop/
│
├── Dataset/
│   └── Crop_recommendation.csv
│
├── Documentation/
│   ├── 1 Brainstorming & Ideation/
│   ├── 2. Requirement Analysis/
│   ├── 3. Project Design Phase/
│   ├── 4. Project Planning Phase/
│   ├── 5. Project Development Phase/
│   ├── 6. Performance Testing/
│   ├── 7. Project Documentation/
│   └── 8. Project Demonstration/
│
├── models/
│   ├── random_forest_model.pkl
│   └── label_encoder.pkl
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   └── 03_Random_Forest_Model.ipynb
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 📊 Dataset

The project uses the **Crop Recommendation Dataset**, which contains agricultural and environmental parameters used to train the machine learning model.

### Input Features

* Nitrogen (N)
* Phosphorus (P)
* Potassium (K)
* Temperature
* Humidity
* pH
* Rainfall

### Target Output

* Recommended Crop

---

# 🔄 Project Workflow

1. Load the Crop Recommendation dataset.
2. Perform Exploratory Data Analysis (EDA).
3. Preprocess and clean the data.
4. Scale numerical features.
5. Split the dataset into training and testing sets.
6. Train the Random Forest Classifier.
7. Evaluate model performance.
8. Save the trained model.
9. Build the Flask web application.
10. Integrate the model with the frontend.
11. Generate crop recommendations based on user input.

---

# 🤖 Machine Learning Model

The project uses the **Random Forest Classifier**, which achieved the highest performance among the evaluated models.

### Model Evaluation Metrics

* Accuracy Score
* Confusion Matrix
* Classification Report

### Final Model

**Random Forest Classifier**

**Model Accuracy:** **99.32%**

---

# 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/aswithamadisetty/OptiCrop.git
```

### Navigate to the Project Directory

```bash
cd OptiCrop
```

### (Optional) Create a Virtual Environment

```bash
python -m venv myenv
```

### Activate the Virtual Environment

**Windows**

```bash
myenv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

# 🌾 How to Use

1. Open the Home Page.
2. Enter the following values:

   * Nitrogen (N)
   * Phosphorus (P)
   * Potassium (K)
   * Temperature
   * Humidity
   * pH
   * Rainfall
3. Click the **Predict Crop** button.
4. View the recommended crop on the Results page.

---

# 📈 Results

* Successfully developed an AI-powered crop recommendation system.
* Achieved **99.32% accuracy** using the Random Forest Classifier.
* Integrated the trained machine learning model with a Flask web application.
* Generated real-time crop recommendations based on user inputs.

---

# 📷 Application Pages

### 🏠 Home Page

Introduces the OptiCrop application and provides access to the crop recommendation system.

### 🌱 Crop Recommendation Page

Allows users to enter soil nutrient values and environmental conditions.

### 📊 Results Page

Displays the recommended crop based on the machine learning prediction.

---

# 🔮 Future Enhancements

* 🌦️ Real-time Weather API integration
* 📡 IoT-based soil sensor integration
* 🌿 Fertilizer recommendation system
* 📱 Android and iOS mobile application
* ☁️ Cloud deployment (AWS, Azure, Google Cloud, Render)
* 🗄️ MySQL/MongoDB database integration
* 🌍 Multilingual support
* 📈 Crop yield prediction
* 🧠 Explainable AI (XAI)
* 👤 User authentication and dashboard

---

# 📚 Documentation

The repository contains complete project documentation, including:

* Brainstorming & Ideation
* Requirement Analysis
* Project Design Phase
* Project Planning Phase
* Project Development Phase
* Performance Testing
* Project Documentation
* Project Demonstration

---

# 👩‍💻 Author

**Aswitha Madisetty**

B.Tech – Computer Science Engineering (Artificial Intelligence)

Vasireddy Venkatadri Institute of Technology (VVIT)

GitHub: https://github.com/aswithamadisetty

---

# 📄 License

This project is developed for **educational and academic purposes**.

---

# ⭐ Support

If you found this project helpful, please consider **starring ⭐ the repository** on GitHub. Your support is appreciated and helps others discover the project.

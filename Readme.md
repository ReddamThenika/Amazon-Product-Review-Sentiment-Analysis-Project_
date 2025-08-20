# Amazon Product Review Sentiment Analysis

A machine learning project that analyzes Amazon product reviews to classify sentiment as positive or negative. The project includes both a complete analysis notebook and an interactive web application for real-time predictions.

## 🚀 Features

- **Sentiment Classification**: ML model that predicts positive/negative sentiment from product reviews
- **Interactive Web App**: Streamlit-based interface for testing custom reviews
- **Complete Analysis**: Jupyter notebook with full data pipeline and model evaluation
- **Pre-trained Model**: Ready-to-use trained model with vectorizer

## 🛠️ Tools & Technologies

- **Programming Language**: Python 3.x
- **Machine Learning**: Scikit-learn
- **Web Framework**: Streamlit
- **Data Analysis**: Pandas, NumPy
- **Text Processing**: TF-IDF Vectorization, NLTK/RegEx
- **Development Environment**: Jupyter Notebook
- **Visualization**: Matplotlib, Seaborn
- **Deployment**: Heroku (configured)

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🔧 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ReddamThenika/Amazon-Product-Review-Sentiment-Analysis-Project.git
   ```

2. **Navigate to project directory**
   ```bash
   cd Amazon-Product-Review-Sentiment-Analysis-Project
   ```

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Running the Web Application

Launch the Streamlit app:
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Exploring the Analysis

Open the Jupyter notebook to see the complete analysis:
```bash
jupyter notebook "Amazon.ipynb"
```

## 📸 Application Demo

### Main Interface
![Main Interface](screenshots/main_interface.png)
*Clean, user-friendly interface with text input area and prediction button*

### Positive Sentiment Prediction
![Positive Prediction](screenshots/positive_prediction.png)
*Example: "Excellent phone with all essential features. Responsive screen and long battery life. Touch feedback is smooth and effective. Looks classy. Little overpriced."*
**Result: ✅ Positive Sentiment**

### Negative Sentiment Prediction  
![Negative Prediction](screenshots/negative_prediction.png)
*Example: "DO NOT BUY SUCH HIGH VALUE MOBILE PHONES FROM AMAZON. Some Seller used to sell preactivated phones as new phone and Amazon also approved those phone as new..."*
**Result: ❌ Negative Sentiment**

## 📁 Project Structure

```
Amazon-Product-Review-Sentiment-Analysis-Project/
│
├── Amazon.ipynb                        # Complete analysis notebook
├── app.py                              # Streamlit web application
├── sentiment_model.pkl                 # Trained ML model
├── vectorizer.pkl                      # TF-IDF vectorizer
├── requirements.txt                    # Python dependencies
├── Amazon-Product-Reviews-Dataset.csv  # Training dataset
├── Procfile                            # Heroku deployment config
├── .gitignore                          # Git ignore file
└── README.md                           # Project documentation
```

## 🔍 Model Details

- **Algorithm**: Logistic Regression / Naive Bayes (specify based on your model)
- **Text Processing**: TF-IDF Vectorization
- **Features**: Cleaned and preprocessed review text
- **Performance**: [Add your accuracy/F1-score here]

## 📊 Dataset

The project uses Amazon product reviews dataset containing:
- Customer reviews text
- Sentiment labels (positive/negative)
- Product information

## 🌐 Deployment

The application is configured for Heroku deployment with included `Procfile`. 

To deploy:
1. Create a Heroku account
2. Install Heroku CLI
3. Follow standard Heroku deployment process

##  Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create Pull Request

##  License

This project is open source and available under the [MIT License](LICENSE).

##  Author

**Reddam Thenika**
- GitHub: [@ReddamThenika](https://github.com/ReddamThenika)

## Acknowledgments

- Amazon for providing the dataset
- Streamlit team for the amazing web framework
- Open source community for various Python libraries

---

⭐ If you found this project helpful, please give it a star!
# 🧠 Twitter Sentiment Engine

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Architecture](#️-architecture)
- [Tech Stack](#️-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Dataset](#-dataset)
- [Model Information](#-model-information)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Project Overview

This project implements a **real-time sentiment analysis system** that classifies text reviews as **Positive** or **Negative**. Built with Streamlit for an intuitive web interface and scikit-learn for machine learning, it provides instant sentiment predictions with a beautiful, interactive UI.

### ✨ Key Highlights

- 🎯 **Real-time Sentiment Classification**
- 🚀 **Fast & Responsive Interface**
- 🧹 **Advanced Text Preprocessing**
- 🤖 **Machine Learning-Powered Analysis**
- 💫 **Beautiful Gradient UI with Animations**
- ⚡ **Optimized Performance**

---

## ⭐ Features

- ✅ **Sentiment Classification** - Classifies text as Positive or Negative
- ✅ **Real-time Analysis** - Get results instantly with visual feedback
- ✅ **Text Preprocessing** - Automatic cleaning and normalization of input text
- ✅ **Interactive UI** - Beautiful Streamlit interface with smooth animations
- ✅ **Sample Data** - Built-in test samples for quick testing
- ✅ **Clear Action** - Reset analysis with one click
- ✅ **Visual Feedback** - Emojis and colors for sentiment representation

---

## 🏗️ Architecture

```
User Input (Text/Review)
        ↓
Text Preprocessing (Cleaning & Normalization)
        ↓
TF-IDF Vectorization
        ↓
Machine Learning Model (Binary Classification)
        ↓
Sentiment Prediction (Positive/Negative)
        ↓
Result Display with Confidence & Emoji
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Backend** | Python 3.8+ |
| **ML Framework** | scikit-learn |
| **Vectorization** | TF-IDF |
| **Data Processing** | pandas, NumPy |
| **NLP** | NLTK |

---

## 📦 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/sentiment-analysis.git
cd sentiment-analysis
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

---

## 💻 Usage

### Web Interface

1. **Open the Application**
   - Run `streamlit run app.py` in your terminal
   - The app opens automatically in your browser

2. **Enter Review Text**
   - Click on the text area
   - Type or paste your review/comment
   - Example: *"I absolutely love this product!"*

3. **Analyze Sentiment**
   - Click the **"🚀 Analyze Sentiment"** button
   - Wait for the analysis (1-2 seconds)
   - View the result with sentiment emoji

4. **Clear Input**
   - Click the **"🗑️ Clear"** button to reset

### Example Inputs

**Positive Reviews:**
- "I absolutely love this! Great job 👏"
- "This is amazing, keep up the good work 💯"
- "Best service I've used in a long time!"

**Negative Reviews:**
- "This is really disappointing 😒"
- "Worst experience ever, not recommended"
- "The app completely broke after the update"

---

## 📁 Project Structure

```
Sentiment Analysis/
│
├── 📄 app.py                          # Streamlit application
├── 🧹 preprocessing.py                # Text preprocessing module
├── 🤖 model.pkl                       # Trained ML model
├── 📊 vectorizer.pkl                  # TF-IDF vectorizer
├── 📓 sent_project.ipynb              # Jupyter notebook (training)
├── 📈 sentiment_data.csv              # Training dataset
├── 📋 requirements.txt                # Dependencies
├── 📝 README.md                       # Documentation
└── 🗂️ __pycache__/                    # Python cache files
```

---

## 🔬 How It Works

### 1. Text Preprocessing
The preprocessing module (`preprocessing.py`) performs:
- Text lowercasing
- Punctuation removal
- Tokenization
- Stop word removal
- Stemming/Lemmatization

### 2. Feature Extraction
- **TF-IDF Vectorization** converts text into numerical features
- Captures word importance relative to the dataset

### 3. Classification
- Pre-trained machine learning model makes predictions
- Returns sentiment label: **Positive (1)** or **Negative (0)**

### 4. Result Display
- Visual feedback with emojis
- Sentiment classification badge
- Clean, user-friendly interface

---

## 📊 Dataset

The model is trained on the `sentiment_data.csv` file containing:
- **Text reviews** - Original customer reviews/comments
- **Sentiment labels** - Binary classification (Positive/Negative)
- **Balanced classes** - Equal positive and negative samples for fair training

### Dataset Statistics
- Dataset is preprocessed and cleaned
- Balanced distribution of positive and negative samples
- Ready for binary classification tasks

---

## 🤖 Model Information

### Model Details
- **Algorithm:** Binary Classification Model
- **Vectorization:** TF-IDF (Term Frequency-Inverse Document Frequency)
- **Input:** Preprocessed text
- **Output:** Sentiment prediction (0 or 1)

### Files
- `model.pkl` - Trained sentiment classification model
- `vectorizer.pkl` - TF-IDF vectorizer for feature extraction

> Both files are pre-trained and ready to use. No retraining required for basic usage.

---

## 🚀 Quick Start Example

```python
import pickle
from preprocessing import preprocess

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Preprocess text
text = "This product is amazing!"
cleaned_text = preprocess(text)

# Make prediction
X = vectorizer.transform([cleaned_text])
prediction = model.predict(X)[0]

# Display result
sentiment = "Positive" if prediction >= 1 else "Negative"
print(f"Sentiment: {sentiment}")
```

---

## 🔧 Configuration

### Streamlit Configuration
You can customize Streamlit settings by creating a `.streamlit/config.toml` file:

```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
```

---

## 🧪 Testing

### Test with Built-in Samples

The app includes sample data for quick testing:

**Positive Samples:**
```python
POSITIVE_SAMPLES = [
    "I absolutely love this! Great job 👏",
    "This is amazing, keep up the good work 💯",
    # ... more samples
]
```

**Negative Samples:**
```python
NEGATIVE_SAMPLES = [
    "This is really disappointing 😒",
    "Worst experience ever, not recommended.",
    # ... more samples
]
```

### Manual Testing
1. Run the application
2. Paste test samples from the code
3. Click "Analyze Sentiment"
4. Verify predictions match expected results

---

## 📈 Performance Optimization

### Tips for Better Results
- Use **clear, complete sentences** for better context
- Avoid **extremely short texts** (single words)
- Proper **punctuation and capitalization** help
- **Original language** (English) for best accuracy

### Performance Metrics
- **Inference Speed:** < 1 second
- **Memory Usage:** Minimal (model size ~MB)
- **Scalability:** Can handle batch predictions with modification

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution:**
```bash
pip install streamlit
```

### Issue: "FileNotFoundError: model.pkl"
**Solution:**
- Ensure `model.pkl` and `vectorizer.pkl` are in the project directory
- Check file paths in `app.py`

### Issue: "No module named 'preprocessing'"
**Solution:**
- Ensure `preprocessing.py` is in the same directory as `app.py`
- Check for typos in import statements

### Issue: App runs slowly
**Solution:**
- Check system resources
- Restart Streamlit: `streamlit run app.py`
- Ensure vectorizer.pkl is optimized

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Steps to Contribute

1. **Fork the repository**
2. **Create your feature branch**
   ```bash
   git checkout -b feature/YourFeature
   ```
3. **Make your changes**
4. **Commit your changes**
   ```bash
   git commit -m 'Add YourFeature'
   ```
5. **Push to the branch**
   ```bash
   git push origin feature/YourFeature
   ```
6. **Open a Pull Request**

### Contribution Ideas
- 🐛 Bug fixes
- ✨ New features (multi-class sentiment, confidence scores)
- 📝 Documentation improvements
- 🎨 UI/UX enhancements
- 🧪 Additional test cases
- 🌍 Multi-language support

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

### MIT License Summary
✅ Commercial use  
✅ Modification  
✅ Distribution  
✅ Private use  


---

## 🙏 Acknowledgments

- **Dataset:** Sentiment data sources
- **Inspiration:** Real-world sentiment analysis applications
- **Tools & Libraries:** Streamlit, scikit-learn, pandas, NumPy, NLTK
- **Community:** Stack Overflow, GitHub discussions

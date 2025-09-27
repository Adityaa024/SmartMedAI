# 🏥 Medicine Recommendation System

A smart, AI-powered web application that predicts diseases from user symptoms and provides comprehensive medical recommendations including medications, diet plans, precautions, and workout suggestions.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![ML](https://img.shields.io/badge/ML-scikit--learn-orange.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.1-purple.svg)

## 🌟 Features

### 🤖 **AI-Powered Predictions**
- **Machine Learning Model**: Support Vector Classifier (SVC) with linear kernel
- **132 Symptoms Recognition**: Comprehensive symptom database
- **41 Disease Classifications**: Covers common to serious medical conditions
- **High Accuracy**: Trained on medical datasets with robust preprocessing

### 🛡️ **Advanced Safety Systems**
- **Safety Filter**: Prevents dangerous single-symptom predictions
- **Minimum Symptom Requirements**: Serious diseases require multiple symptoms
- **Smart Alternatives**: Redirects risky predictions to safer alternatives
- **Medical Disclaimers**: Clear warnings about professional consultation

### 🧠 **Intelligent Input Processing**
- **Symptom Aliases**: Maps user-friendly terms (e.g., "fever" → "high_fever")
- **Keyword Matching**: Understands natural language input
- **Typo Tolerance**: Handles misspelled symptoms
- **Input Validation**: Comprehensive symptom verification

### 📊 **Confidence Scoring**
- **Dynamic Confidence**: Based on symptom count and medical logic
- **Confidence Indicators**: Visual feedback (30%-85% range)
- **Recommendation Strength**: Tailored advice based on confidence levels

### 💊 **Comprehensive Recommendations**
- **Medications**: Clean, formatted medicine suggestions
- **Diet Plans**: Nutritional recommendations for recovery
- **Precautions**: 4-point safety measures
- **Workout Plans**: Appropriate exercise recommendations
- **Disease Descriptions**: Detailed medical condition explanations

## 🏗️ **System Architecture**

### **Tech Stack**
```
Backend:     Flask 2.3.3 (Python Web Framework)
ML/AI:       scikit-learn 1.3.0 (Machine Learning)
Data:        Pandas 2.0.3 (Data Processing)
Math:        NumPy 1.24.3 (Numerical Computing)
Frontend:    Bootstrap 5.3.1 + HTML5 + CSS3
Storage:     CSV Files + Pickle (Model Serialization)
```

### **Project Structure**
```
Medicine-Recommendation-System/
├── 📁 models/
│   ├── svc.pkl                          # Trained ML model
│   └── Medicine Recommendation System.ipynb # Model training notebook
├── 📁 dataset/
│   ├── Training.csv                     # Main training data
│   ├── medications.csv                  # Disease → Medicine mapping
│   ├── diets.csv                       # Diet recommendations
│   ├── precautions_df.csv              # Safety precautions
│   ├── workout_df.csv                  # Exercise plans
│   ├── description.csv                 # Disease descriptions
│   └── Symptom-severity.csv            # Symptom severity ratings
├── 📁 templates/
│   ├── index.html                      # Main interface
│   ├── about.html                      # About page
│   ├── blog.html                       # Blog/Info page
│   ├── contact.html                    # Contact page
│   └── developer.html                  # Developer info
├── 📁 static/
│   └── img.png                         # Application logo
├── main.py                             # Flask application (MAIN)
├── safety_filter.py                   # Safety rules & filtering
├── confidence_system.py               # Prediction confidence scoring  
├── symptom_aliases.py                 # User-friendly symptom mapping
├── requirements.txt                   # Python dependencies
└── README.md                          # This file
```

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.10 or higher
- pip (Python package manager)

### **Installation**

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd Medicine-Recommendation-System
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install Flask==2.3.3 numpy==1.24.3 pandas==2.0.3 scikit-learn==1.3.0
   ```

3. **Run the Application**
   ```bash
   python main.py
   ```

4. **Access the Application**
   ```
   🌐 Open your browser and navigate to:
   http://127.0.0.1:5000
   ```

## 🔄 **How It Works**

### **Step-by-Step Process**

1. **🔤 Input Processing**
   ```
   User Input: "fever, headache, cough"
   ↓
   Split & Clean: ['fever', 'headache', 'cough']
   ↓  
   Apply Aliases: ['high_fever', 'headache', 'cough']
   ↓
   Validate: All symptoms recognized ✅
   ```

2. **🤖 ML Prediction**
   ```python
   # Create input vector (132 features)
   input_vector = np.zeros(132)
   input_vector[25] = 1  # high_fever
   input_vector[31] = 1  # headache  
   input_vector[24] = 1  # cough
   
   # Get prediction
   prediction = svc.predict([input_vector])
   disease = "Common Cold"
   ```

3. **🛡️ Safety Check**
   ```python
   # Check dangerous predictions
   if is_dangerous_prediction("Common Cold", symptoms):
       # Apply safety filter (not needed for Common Cold)
       pass
   else:
       # Prediction is safe ✅
       final_disease = "Common Cold"
   ```

4. **📊 Confidence Scoring**
   ```python
   # Calculate confidence
   confidence = calculate_confidence(3_symptoms, "Common Cold")
   # Result: 70% confidence (3 symptoms = good confidence)
   ```

5. **💊 Generate Recommendations**
   ```python
   recommendations = {
       'medications': 'Paracetamol, Cough syrup',
       'diet': 'Warm fluids, Vitamin C rich foods',
       'precautions': ['Rest well', 'Stay hydrated', 'Avoid cold', 'Isolate if needed'],
       'workout': 'Light walking only, avoid intense exercise'
   }
   ```

## 📋 **Usage Examples**

### **Example 1: Simple Cold Symptoms**
```
Input: "fever, runny nose, cough"
Output:
├── Disease: Common Cold (75% confidence)
├── Medications: Paracetamol, Decongestant
├── Diet: Warm liquids, Vitamin C
├── Precautions: Rest, Stay warm, Hydrate
└── Workout: Light activities only
```

### **Example 2: Digestive Issues**
```
Input: "stomach pain, vomiting, diarrhea"  
Output:
├── Disease: Gastroenteritis (80% confidence)
├── Medications: ORS, Anti-emetic
├── Diet: BRAT diet, Clear fluids
├── Precautions: Hydration, Bland foods
└── Workout: Rest, avoid exercise
```

### **Example 3: Safety Filter in Action**
```
Input: "headache" (single symptom)
Original Prediction: Brain hemorrhage ❌
Safety Filter Applied: ✅
Final Output: Migraine (30% confidence) + Safety warning
```

## 🛡️ **Safety Features**

### **Dangerous Prediction Prevention**
The system prevents risky single-symptom predictions:

```python
DANGEROUS_PREDICTIONS = {
    'AIDS': Requires 4+ symptoms,
    'Heart attack': Requires 3+ symptoms,
    'Brain hemorrhage': Filtered to 'Migraine',
    'Tuberculosis': Requires 3+ symptoms
}
```

### **Safe Alternatives**
```python
SAFE_MAPPINGS = {
    'fever' → 'Common Cold',
    'headache' → 'Migraine', 
    'joint_pain' → 'Arthritis',
    'stomach_pain' → 'Gastroenteritis'
}
```

## 🧪 **Testing**

The system includes comprehensive test files:

```bash
# Test safety filters
python test_safety.py

# Test enhanced features  
python test_enhanced_system.py

# Test predictions
python final_test.py

# Comprehensive system test
python final_system_test.py
```

## 📊 **Model Performance**

### **Training Results**
```
Model: Support Vector Classifier (Linear Kernel)
Training Accuracy: ~95%
Test Accuracy: ~90%
Cross-validation: Robust performance
Features: 132 symptoms
Classes: 41 diseases
```

### **Model Comparison**
During development, multiple models were tested:
- **SVC (Linear)**: ✅ Selected (Best Performance)
- Random Forest: Good accuracy, slower
- Gradient Boosting: High accuracy, overfitting risk
- K-Neighbors: Fast, lower accuracy
- Naive Bayes: Fast, moderate accuracy

## 🎨 **User Interface**

### **Modern Design Features**
- 📱 **Responsive Design**: Works on desktop, tablet, mobile
- 🎨 **Bootstrap 5.3.1**: Modern, clean interface
- 🌈 **Gradient Backgrounds**: Attractive visual design
- ⚡ **Interactive Forms**: Real-time feedback
- 📋 **Card-based Layout**: Organized information display
- 🔔 **Smart Notifications**: Warnings and confirmations

### **Pages Available**
- **Home (`/`)**: Main symptom input and results
- **About (`/about`)**: System information
- **Blog (`/blog`)**: Technical details and development story
- **Contact (`/contact`)**: Contact information
- **Developer (`/developer`)**: Developer profile

## 🔧 **Configuration**

### **Environment Variables**
```python
# Flask Configuration
DEBUG = True  # Set to False in production
HOST = '127.0.0.1'
PORT = 5000
```

### **Model Configuration**
```python
# ML Model Settings
KERNEL = 'linear'           # SVC kernel type
RANDOM_STATE = 42           # For reproducibility
TEST_SIZE = 0.3             # Train/test split ratio
```

## 🚨 **Important Disclaimers**

⚠️ **MEDICAL DISCLAIMER**: This system is for educational and informational purposes only. It is not intended to be a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers with questions about medical conditions.

### **Limitations**
- Not a replacement for professional medical consultation
- Based on training data patterns, not real-time medical knowledge
- Should not be used for emergency medical situations
- Predictions are probabilistic, not definitive diagnoses

## 🛠️ **Development**

### **Adding New Features**

1. **Add New Symptoms**:
   ```python
   # Update symptoms_dict in main.py
   symptoms_dict['new_symptom'] = next_index
   ```

2. **Add New Diseases**:
   ```python
   # Update diseases_list in main.py
   diseases_list[next_index] = 'New Disease'
   ```

3. **Modify Safety Rules**:
   ```python
   # Update safety_filter.py
   DANGEROUS_SINGLE_SYMPTOM_PREDICTIONS['New Disease'] = ['symptom1', 'symptom2']
   ```

### **Model Retraining**
```python
# Use the Jupyter notebook:
# models/Medicine Recommendation System.ipynb

# 1. Update training data
# 2. Retrain model  
# 3. Save new model
# 4. Test performance
# 5. Deploy updated model
```

## 📈 **Future Enhancements**

### **Planned Features**
- [ ] **Multi-language Support**: Support for local languages
- [ ] **Symptom Severity**: Incorporate symptom intensity levels  
- [ ] **Age/Gender Factors**: Demographic-based predictions
- [ ] **Drug Interaction Checker**: Medication safety verification
- [ ] **Medical History Integration**: Previous condition awareness
- [ ] **Telemedicine Integration**: Connect with healthcare providers
- [ ] **Mobile App**: Native iOS/Android applications
- [ ] **API Endpoints**: RESTful API for third-party integration

### **Technical Improvements**
- [ ] **Model Updates**: Retrain with latest medical data
- [ ] **Performance Optimization**: Faster prediction algorithms
- [ ] **Database Integration**: Replace CSV with proper database
- [ ] **User Accounts**: Personal medical history tracking
- [ ] **Analytics Dashboard**: Usage statistics and insights
- [ ] **A/B Testing**: Continuous improvement framework

## 🤝 **Contributing**

We welcome contributions! Please see our contributing guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Add tests for new functionality
5. Commit your changes (`git commit -am 'Add new feature'`)
6. Push to the branch (`git push origin feature/new-feature`)
7. Create a Pull Request

### **Development Setup**
```bash
# 1. Clone your fork
git clone <your-fork-url>

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
python -m pytest

# 5. Start development server
python main.py
```

## 📝 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 **Team**

- **Developer**: [Your Name]
- **ML Engineer**: [Your Name]
- **UI/UX Designer**: [Your Name]

## 📞 **Support**

- **Issues**: [GitHub Issues](link-to-issues)
- **Email**: [your-email@domain.com]
- **Documentation**: [Project Wiki](link-to-wiki)

## 🙏 **Acknowledgments**

- Medical datasets used for training
- Flask community for excellent documentation
- scikit-learn team for robust ML tools
- Bootstrap team for responsive design framework
- Open source contributors and testers

---

**⭐ If this project helped you, please give it a star on GitHub!**

---

*Last updated: September 27, 2025*

.

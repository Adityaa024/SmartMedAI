# Safety rules for medical predictions
# These rules prevent dangerous single-symptom predictions

DANGEROUS_SINGLE_SYMPTOM_PREDICTIONS = {
    'AIDS': ['high_fever', 'headache', 'fatigue', 'weight_loss', 'nausea'],
    'Heart attack': ['chest_pain', 'fast_heart_rate'],
    'Tuberculosis': ['cough', 'high_fever'],
    'Malaria': ['high_fever', 'headache', 'chills'],
    'Dengue': ['high_fever', 'headache'],
    'Hepatitis A': ['high_fever', 'nausea'],
    'Hepatitis B': ['high_fever', 'fatigue'],
    'Hepatitis C': ['fatigue', 'nausea'],
    'Diabetes': ['excessive_hunger', 'fatigue', 'weight_loss'],
    'Hypertension': ['headache', 'dizziness'],
    'Paralysis (brain hemorrhage)': ['headache', 'dizziness', 'weakness_in_limbs'],
    'Urinary tract infection': ['joint_pain', 'muscle_pain', 'knee_pain', 'hip_joint_pain', 'headache', 'back_pain', 'cough', 'fatigue', 'nausea'],  # UTI shouldn't predict from these unrelated symptoms
    'Drug Reaction': ['stomach_pain', 'nausea', 'headache'],
    'Peptic ulcer disease': ['stomach_pain', 'nausea']
}

# More reasonable single-symptom predictions
SAFE_SINGLE_SYMPTOM_MAPPINGS = {
    'high_fever': 'Common Cold',
    'headache': 'Migraine', 
    'cough': 'Common Cold',
    'runny_nose': 'Common Cold',
    'continuous_sneezing': 'Allergy',
    'itching': 'Allergy',
    'skin_rash': 'Allergy',
    'stomach_pain': 'Gastroenteritis',
    'vomiting': 'Gastroenteritis',
    'diarrhoea': 'Gastroenteritis',
    'nausea': 'Gastroenteritis',
    'back_pain': 'Cervical spondylosis',
    'joint_pain': 'Arthritis',
    'muscle_pain': 'Arthritis',
    'knee_pain': 'Arthritis',
    'hip_joint_pain': 'Arthritis',
    'neck_pain': 'Cervical spondylosis',
    'fatigue': 'Common Cold',
    'dizziness': 'Migraine',
    'chest_pain': 'GERD',
    'acidity': 'GERD',
    'constipation': 'GERD',
    'burning_micturition': 'Urinary tract infection',
    'abdominal_pain': 'Gastroenteritis',
    'mild_fever': 'Common Cold',
    'throat_irritation': 'Common Cold',
    'congestion': 'Common Cold',
    'sinus_pressure': 'Allergy',
    'redness_of_eyes': 'Allergy',
    'watering_from_eyes': 'Allergy'
}

def is_dangerous_prediction(predicted_disease, symptoms_used):
    """
    Check if a prediction is potentially dangerous given the symptoms used
    """
    if predicted_disease in DANGEROUS_SINGLE_SYMPTOM_PREDICTIONS:
        if len(symptoms_used) <= 2:  # Single or very few symptoms
            dangerous_symptoms = DANGEROUS_SINGLE_SYMPTOM_PREDICTIONS[predicted_disease]
            if any(symptom in dangerous_symptoms for symptom in symptoms_used):
                return True
    return False

def get_safe_alternative(predicted_disease, symptoms_used):
    """
    Get a safer alternative prediction for dangerous single-symptom cases
    """
    if len(symptoms_used) == 1:
        symptom = symptoms_used[0]
        if symptom in SAFE_SINGLE_SYMPTOM_MAPPINGS:
            return SAFE_SINGLE_SYMPTOM_MAPPINGS[symptom]
    
    # Default safer alternatives for dangerous diseases with few symptoms
    safe_alternatives = {
        'AIDS': 'Common Cold',
        'Heart attack': 'GERD', 
        'Tuberculosis': 'Common Cold',
        'Malaria': 'Common Cold',
        'Dengue': 'Common Cold',
        'Hepatitis A': 'Gastroenteritis',
        'Hepatitis B': 'Gastroenteritis', 
        'Hepatitis C': 'Gastroenteritis',
        'Diabetes': 'Hypoglycemia',
        'Hypertension': 'Migraine',
        'Paralysis (brain hemorrhage)': 'Migraine',
        'Urinary tract infection': 'Arthritis',  # When UTI is predicted from joint pain
        'Drug Reaction': 'Gastroenteritis',
        'Peptic ulcer disease': 'Gastroenteritis'
    }
    
    return safe_alternatives.get(predicted_disease, 'Common Cold')

MINIMUM_SYMPTOMS_FOR_SERIOUS_DISEASES = {
    'AIDS': 4,
    'Heart attack': 3,
    'Tuberculosis': 3,
    'Malaria': 3,
    'Dengue': 3,
    'Hepatitis A': 3,
    'Hepatitis B': 3,
    'Hepatitis C': 3,
    'Cancer': 4,
    'Diabetes': 3,
    'Hypertension': 2,
    'Paralysis (brain hemorrhage)': 3,
    'Drug Reaction': 2,
    'Peptic ulcer disease': 2
}
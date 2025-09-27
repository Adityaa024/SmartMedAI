# Confidence scoring system for predictions

def calculate_prediction_confidence(symptoms, predicted_disease, model_probabilities=None):
    """
    Calculate confidence score for a prediction based on number of symptoms
    and medical logic
    """
    
    # Base confidence based on number of symptoms
    num_symptoms = len(symptoms)
    if num_symptoms == 1:
        base_confidence = 30  # Very low for single symptoms
    elif num_symptoms == 2:
        base_confidence = 50
    elif num_symptoms == 3:
        base_confidence = 70
    elif num_symptoms >= 4:
        base_confidence = 85
    else:
        base_confidence = 20
    
    # Adjust based on medical logic
    confidence_modifiers = {
        # High confidence diseases with specific symptoms
        'Urinary tract infection': {
            'high_confidence_symptoms': ['burning_micturition', 'frequent_urination', 'blood_in_urine'],
            'bonus': 20
        },
        'Fungal infection': {
            'high_confidence_symptoms': ['itching', 'skin_rash', 'skin_peeling'],
            'bonus': 15
        },
        'Common Cold': {
            'high_confidence_symptoms': ['cough', 'runny_nose', 'continuous_sneezing'],
            'bonus': 15
        },
        'Arthritis': {
            'high_confidence_symptoms': ['joint_pain', 'muscle_pain', 'knee_pain', 'hip_joint_pain'],
            'bonus': 15
        },
        'Migraine': {
            'high_confidence_symptoms': ['headache', 'nausea', 'visual_disturbances'],
            'bonus': 15
        },
        'GERD': {
            'high_confidence_symptoms': ['acidity', 'chest_pain', 'heartburn'],
            'bonus': 15
        },
        'Gastroenteritis': {
            'high_confidence_symptoms': ['stomach_pain', 'vomiting', 'diarrhoea'],
            'bonus': 15
        }
    }
    
    # Apply disease-specific modifiers
    if predicted_disease in confidence_modifiers:
        modifier_info = confidence_modifiers[predicted_disease]
        matching_symptoms = [s for s in symptoms if s in modifier_info['high_confidence_symptoms']]
        if matching_symptoms:
            base_confidence += modifier_info['bonus'] * len(matching_symptoms) / len(symptoms)
    
    # Penalize dangerous predictions that were filtered
    serious_diseases = ['AIDS', 'Heart attack', 'Tuberculosis', 'Malaria', 'Dengue', 'Paralysis (brain hemorrhage)']
    if predicted_disease in serious_diseases and num_symptoms < 3:
        base_confidence = max(10, base_confidence - 40)  # Heavy penalty
    
    # Cap the confidence
    confidence = min(95, max(5, int(base_confidence)))
    
    return confidence

def get_confidence_message(confidence):
    """Get a user-friendly confidence message"""
    if confidence >= 80:
        return "High confidence", "🟢"
    elif confidence >= 60:
        return "Medium confidence", "🟡" 
    elif confidence >= 40:
        return "Low confidence", "🟠"
    else:
        return "Very low confidence", "🔴"

def get_recommendation_strength(confidence):
    """Get recommendation strength based on confidence"""
    if confidence >= 80:
        return "Strong recommendation"
    elif confidence >= 60:
        return "Moderate recommendation"
    elif confidence >= 40:
        return "Weak recommendation - consider adding more symptoms"
    else:
        return "Very weak recommendation - please provide more symptoms"

from flask import Flask, request, render_template, jsonify  # Import jsonify
import numpy as np
import pandas as pd
import pickle
import re
from symptom_aliases import symptom_aliases
from safety_filter import is_dangerous_prediction, get_safe_alternative, MINIMUM_SYMPTOMS_FOR_SERIOUS_DISEASES
from confidence_system import calculate_prediction_confidence, get_confidence_message, get_recommendation_strength


# flask app
app = Flask(__name__)



# load databasedataset===================================
sym_des = pd.read_csv("dataset/symtoms_df.csv")
precautions = pd.read_csv("dataset/precautions_df.csv")
workout = pd.read_csv("dataset/workout_df.csv")
description = pd.read_csv("dataset/description.csv")
medications = pd.read_csv('dataset/medications.csv')
diets = pd.read_csv("dataset/diets.csv")


# load model===========================================
svc = pickle.load(open('models/svc.pkl','rb'))


#============================================================
# custome and helping functions
#==========================helper funtions================
def helper(dis):
    desc = description[description['Disease'] == dis]['Description']
    desc = " ".join([w for w in desc])

    pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
    pre = [col for col in pre.values]

    med = medications[medications['Disease'] == dis]['Medication']
    med = [med for med in med.values]

    die = diets[diets['Disease'] == dis]['Diet']
    die = [die for die in die.values]

    wrkout = workout[workout['disease'] == dis]['workout']
    wrkout = [w for w in wrkout.values]

    return desc,pre,med,die,wrkout

def format_medication_list(med_list):
    """Convert medication string list to readable format"""
    if not med_list or len(med_list) == 0:
        return "No specific medications recommended. Please consult a doctor."
    
    # Get the medication string
    med_string = med_list[0]
    
    # Remove brackets and quotes, split by comma
    if isinstance(med_string, str):
        # Clean the string format: "['item1', 'item2']"
        clean_string = med_string.strip("[]").replace("'", "").replace('"', '')
        medications_list = [med.strip() for med in clean_string.split(',')]
        return ", ".join(medications_list)
    
    return str(med_string)

def enhanced_symptom_matching(user_input):
    """Simple NLP-like keyword matching for symptoms"""
    user_input = user_input.lower().strip()
    matched_symptoms = []
    
    # First try direct alias matching
    if user_input in symptom_aliases:
        matched_symptoms.append(symptom_aliases[user_input])
    
    # Then try keyword-based matching
    symptom_keywords = {
        'fever': ['fever', 'fevery', 'hot', 'temperature', 'burning'],
        'cough': ['cough', 'coughing', 'coughy', 'hack'],
        'headache': ['headache', 'head pain', 'head hurt', 'migraine'],
        'joint_pain': ['joint pain', 'joints hurt', 'painful joints', 'arthritis', 'joint ache'],
        'stomach_pain': ['stomach pain', 'stomach hurt', 'belly pain', 'tummy ache', 'abdominal pain'],
        'chest_pain': ['chest pain', 'chest hurt', 'heart pain'],
        'back_pain': ['back pain', 'backache', 'spine pain'],
        'muscle_weakness': ['weak', 'weakness', 'tired muscles', 'muscle weakness'],
        'fatigue': ['tired', 'exhausted', 'fatigue', 'energy low'],
        'nausea': ['nausea', 'sick', 'queasy', 'feel sick'],
        'vomiting': ['vomit', 'vomiting', 'throw up', 'throwing up'],
        'diarrhea': ['diarrhea', 'loose stool', 'watery stool'],
        'constipation': ['constipation', 'hard stool', 'difficult bowel'],
        'shortness_of_breath': ['shortness of breath', 'breathing problem', 'cant breathe'],
        'dizziness': ['dizzy', 'dizziness', 'lightheaded', 'spinning'],
        'skin_rash': ['rash', 'skin problem', 'red skin', 'itchy skin'],
        'sore_throat': ['sore throat', 'throat pain', 'throat hurt']
    }
    
    # Check for keyword matches
    for symptom, keywords in symptom_keywords.items():
        for keyword in keywords:
            if keyword in user_input:
                if symptom not in matched_symptoms:
                    matched_symptoms.append(symptom)
                break
    
    return matched_symptoms if matched_symptoms else [user_input]

symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}
diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer disease', 1: 'AIDS', 12: 'Diabetes', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}

# Model Prediction function
def get_predicted_value(patient_symptoms):
    input_vector = np.zeros(len(symptoms_dict))
    unrecognized_symptoms = []
    
    for item in patient_symptoms:
        # Convert to lowercase and strip spaces
        item = item.lower().strip()
        
        if item in symptoms_dict:
            input_vector[symptoms_dict[item]] = 1
        else:
            # Try to find close matches
            found_match = False
            for symptom_key in symptoms_dict.keys():
                if item in symptom_key or symptom_key in item:
                    input_vector[symptoms_dict[symptom_key]] = 1
                    found_match = True
                    break
            
            if not found_match:
                unrecognized_symptoms.append(item)
    
    if unrecognized_symptoms:
        print(f"Warning: Unrecognized symptoms: {unrecognized_symptoms}")
    
    # Get the model's prediction
    raw_prediction = diseases_list[svc.predict([input_vector])[0]]
    
    # Apply safety filter
    if is_dangerous_prediction(raw_prediction, patient_symptoms):
        safe_prediction = get_safe_alternative(raw_prediction, patient_symptoms)
        print(f"Safety filter: Changed '{raw_prediction}' to '{safe_prediction}' for symptoms: {patient_symptoms}")
        return safe_prediction, True  # Return tuple (prediction, was_filtered)
    
    # Check if serious disease requires more symptoms
    if raw_prediction in MINIMUM_SYMPTOMS_FOR_SERIOUS_DISEASES:
        min_required = MINIMUM_SYMPTOMS_FOR_SERIOUS_DISEASES[raw_prediction]
        if len(patient_symptoms) < min_required:
            safe_prediction = get_safe_alternative(raw_prediction, patient_symptoms)
            print(f"Safety filter: {raw_prediction} requires {min_required}+ symptoms, got {len(patient_symptoms)}. Changed to '{safe_prediction}'")
            return safe_prediction, True
    
    return raw_prediction, False




# creating routes========================================


@app.route("/")
def index():
    return render_template("index.html")

# Define a route for the home page
@app.route('/predict', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        # mysysms = request.form.get('mysysms')
        # print(mysysms)
        print(symptoms)
        if symptoms =="Symptoms":
            message = "Please either write symptoms or you have written misspelled symptoms"
            return render_template('index.html', message=message)
        else:

            # Split the user's input into a list of symptoms (assuming they are comma-separated)
            user_symptoms = [s.strip() for s in symptoms.split(',')]
            # Remove any extra characters, if any
            user_symptoms = [symptom.strip("[]' ") for symptom in user_symptoms]
            
            # Check if any symptoms are valid
            valid_symptoms = []
            invalid_symptoms = []
            suggestions = []
            
            for symptom in user_symptoms:
                original_symptom = symptom
                symptom = symptom.lower().strip().replace(' ', '_')
                
                # Check direct match
                if symptom in symptoms_dict:
                    valid_symptoms.append(symptom)
                # Check alias mapping
                elif symptom in symptom_aliases:
                    mapped_symptom = symptom_aliases[symptom]
                    valid_symptoms.append(mapped_symptom)
                    suggestions.append(f"'{original_symptom}' → '{mapped_symptom}'")
                else:
                    # Try enhanced keyword matching
                    matched_symptoms = enhanced_symptom_matching(original_symptom)
                    found_valid = False
                    
                    for matched_symptom in matched_symptoms:
                        if matched_symptom in symptoms_dict:
                            valid_symptoms.append(matched_symptom)
                            if matched_symptom != original_symptom:
                                suggestions.append(f"'{original_symptom}' → '{matched_symptom}'")
                            found_valid = True
                            break
                    
                    if not found_valid:
                        # Try to find partial matches (fallback)
                        found_match = False
                        for symptom_key in symptoms_dict.keys():
                            if symptom in symptom_key or symptom_key in symptom:
                                valid_symptoms.append(symptom_key)
                                suggestions.append(f"'{original_symptom}' → '{symptom_key}'")
                                found_match = True
                                break
                        
                        if not found_match:
                            invalid_symptoms.append(original_symptom)
            
            if not valid_symptoms:
                message = f"No valid symptoms found. Invalid symptoms: {', '.join(invalid_symptoms)}. Please check the symptom list and try again."
                return render_template('index.html', message=message)
            
            # Create warning/info messages
            warning_message = None
            if invalid_symptoms and suggestions:
                warning_message = f"Some symptoms were corrected: {'; '.join(suggestions)}. Invalid: {', '.join(invalid_symptoms)}"
            elif invalid_symptoms:
                warning_message = f"Warning: Some symptoms were not recognized: {', '.join(invalid_symptoms)}"
            elif suggestions:
                warning_message = f"Symptoms corrected: {'; '.join(suggestions)}"
            
            predicted_disease, was_filtered = get_predicted_value(valid_symptoms)
            
            # Calculate confidence score
            confidence = calculate_prediction_confidence(valid_symptoms, predicted_disease)
            confidence_msg, confidence_icon = get_confidence_message(confidence)
            recommendation_strength = get_recommendation_strength(confidence)
            
            if was_filtered:
                if warning_message:
                    warning_message += f" | Safety filter applied: Prediction adjusted for safety."
                else:
                    warning_message = "Safety filter applied: Prediction adjusted for safety based on symptom count."
                # Lower confidence for filtered predictions
                confidence = max(10, confidence - 20)
                confidence_msg, confidence_icon = get_confidence_message(confidence)
                    
            dis_des, precautions, medications, rec_diet, workout = helper(predicted_disease)

            my_precautions = []
            if len(precautions) > 0:
                for i in precautions[0]:
                    my_precautions.append(i)

            # Format medications for better display
            formatted_medications = format_medication_list(medications)

            return render_template('index.html', predicted_disease=predicted_disease, dis_des=dis_des,
                                   my_precautions=my_precautions, medications=formatted_medications, my_diet=rec_diet,
                                   workout=workout, warning_message=warning_message, 
                                   confidence=confidence, confidence_msg=confidence_msg, 
                                   confidence_icon=confidence_icon, recommendation_strength=recommendation_strength,
                                   medical_disclaimer="⚠️ DISCLAIMER: This is for educational purposes only. Always consult a qualified healthcare professional for medical advice.")

    return render_template('index.html')



# about view funtion and path
@app.route('/about')
def about():
    return render_template("about.html")
# contact view funtion and path
@app.route('/contact')
def contact():
    return render_template("contact.html")

# developer view funtion and path
@app.route('/developer')
def developer():
    return render_template("developer.html")

# about view funtion and path
@app.route('/blog')
def blog():
    return render_template("blog.html")


if __name__ == '__main__':

    app.run(debug=True)

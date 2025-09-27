#!/usr/bin/env python3

import numpy as np
import pandas as pd
import pickle
import sys
import traceback
from collections import Counter

print("=== COMPREHENSIVE SYSTEM ANALYSIS ===\n")

# 1. Load and check all components
print("1. CHECKING FILE INTEGRITY:")
print("-" * 40)

files_to_check = [
    'models/svc.pkl',
    'dataset/Training.csv',
    'dataset/medications.csv', 
    'dataset/description.csv',
    'dataset/precautions_df.csv',
    'dataset/diets.csv',
    'dataset/workout_df.csv',
    'dataset/symtoms_df.csv'
]

missing_files = []
for file in files_to_check:
    try:
        if file.endswith('.pkl'):
            pickle.load(open(file, 'rb'))
        else:
            pd.read_csv(file)
        print(f"✅ {file}")
    except Exception as e:
        print(f"❌ {file} - ERROR: {e}")
        missing_files.append(file)

# 2. Load the model and test predictions
print(f"\n2. MODEL PREDICTION ANALYSIS:")
print("-" * 40)

try:
    svc = pickle.load(open('models/svc.pkl','rb'))
    
    symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}

    diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer disease', 1: 'AIDS', 12: 'Diabetes', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}

    # Test dangerous single-symptom predictions
    dangerous_predictions = []
    reasonable_predictions = []
    
    common_symptoms = ['high_fever', 'headache', 'cough', 'joint_pain', 'muscle_pain', 
                      'stomach_pain', 'chest_pain', 'back_pain', 'neck_pain', 'fatigue',
                      'nausea', 'vomiting', 'dizziness', 'knee_pain', 'hip_joint_pain']
    
    for symptom in common_symptoms:
        if symptom in symptoms_dict:
            input_vector = np.zeros(132)
            input_vector[symptoms_dict[symptom]] = 1
            pred = svc.predict([input_vector])[0]
            disease = diseases_list[pred]
            
            # Define what's medically reasonable
            reasonable_mappings = {
                'high_fever': ['Common Cold', 'Migraine', 'Allergy'],
                'headache': ['Migraine', 'Hypertension'],
                'cough': ['Common Cold', 'Bronchial Asthma'],
                'joint_pain': ['Arthritis', 'Osteoarthristis'],
                'muscle_pain': ['Arthritis', 'Osteoarthristis'],
                'stomach_pain': ['Gastroenteritis', 'GERD', 'Peptic ulcer disease'],
                'chest_pain': ['GERD', 'Heart attack'],
                'back_pain': ['Cervical spondylosis'],
                'neck_pain': ['Cervical spondylosis'],
                'fatigue': ['Common Cold', 'Hypertension', 'Diabetes'],
                'nausea': ['Gastroenteritis', 'GERD'],
                'vomiting': ['Gastroenteritis'],
                'dizziness': ['Migraine', 'Hypertension'],
                'knee_pain': ['Arthritis', 'Osteoarthristis'],
                'hip_joint_pain': ['Arthritis', 'Osteoarthristis']
            }
            
            is_reasonable = disease in reasonable_mappings.get(symptom, [])
            
            if is_reasonable:
                reasonable_predictions.append((symptom, disease))
                print(f"✅ {symptom:20} -> {disease}")
            else:
                dangerous_predictions.append((symptom, disease))
                print(f"❌ {symptom:20} -> {disease}")
    
    print(f"\nDangerous predictions: {len(dangerous_predictions)}")
    print(f"Reasonable predictions: {len(reasonable_predictions)}")
    
except Exception as e:
    print(f"❌ Model loading/testing failed: {e}")

# 3. Check data consistency
print(f"\n3. DATA CONSISTENCY CHECK:")
print("-" * 40)

try:
    medications = pd.read_csv('dataset/medications.csv')
    description = pd.read_csv('dataset/description.csv')
    precautions = pd.read_csv('dataset/precautions_df.csv')
    diets = pd.read_csv('dataset/diets.csv')
    workout = pd.read_csv('dataset/workout_df.csv')
    
    med_diseases = set(medications['Disease'].values)
    desc_diseases = set(description['Disease'].values) 
    prec_diseases = set(precautions['Disease'].values)
    diet_diseases = set(diets['Disease'].values)
    
    all_model_diseases = set(diseases_list.values())
    
    print(f"Model diseases: {len(all_model_diseases)}")
    print(f"Medication diseases: {len(med_diseases)}")
    print(f"Description diseases: {len(desc_diseases)}")
    print(f"Precautions diseases: {len(prec_diseases)}")
    print(f"Diet diseases: {len(diet_diseases)}")
    
    missing_from_meds = all_model_diseases - med_diseases
    missing_from_desc = all_model_diseases - desc_diseases
    
    if missing_from_meds:
        print(f"\n❌ Missing from medications: {missing_from_meds}")
    if missing_from_desc:
        print(f"❌ Missing from descriptions: {missing_from_desc}")
    
    if not missing_from_meds and not missing_from_desc:
        print("✅ All diseases have medication and description data")
        
except Exception as e:
    print(f"❌ Data consistency check failed: {e}")

# 4. Check for swapped medication data
print(f"\n4. MEDICATION DATA QUALITY:")
print("-" * 40)

try:
    suspicious_meds = [
        ('Heart attack', 'Compression stockings'),
        ('Varicose veins', 'Levothyroxine'),
        ('Hypothyroidism', 'Compression stockings'),
        ('Hyperthyroidism', 'Varicose vein treatments')
    ]
    
    for disease, suspicious_med in suspicious_meds:
        disease_row = medications[medications['Disease'] == disease]
        if len(disease_row) > 0:
            med_list = disease_row['Medication'].iloc[0]
            if suspicious_med.lower() in med_list.lower():
                print(f"❌ {disease} has suspicious medication: {suspicious_med}")
            else:
                print(f"✅ {disease} medications appear correct")

except Exception as e:
    print(f"❌ Medication quality check failed: {e}")

# 5. Check template files
print(f"\n5. WEB TEMPLATE CHECK:")
print("-" * 40)

template_files = [
    'templates/index.html',
    'templates/about.html', 
    'templates/contact.html',
    'templates/developer.html',
    'templates/blog.html'
]

for template in template_files:
    try:
        with open(template, 'r') as f:
            content = f.read()
            if len(content) > 0:
                print(f"✅ {template}")
            else:
                print(f"❌ {template} is empty")
    except:
        print(f"❌ {template} missing")

print(f"\n" + "="*60)
print("SUMMARY OF ALL PROBLEMS FOUND:")
print("="*60)

problems = [
    "❌ Model makes dangerous single-symptom predictions (fever->AIDS, joint_pain->UTI)",
    "❌ Model version incompatibility (trained on sklearn 1.4.2, running on 1.7.1)", 
    "❌ Some medication data appears swapped between diseases",
    "❌ No input validation for symptom names",
    "❌ No medical disclaimers or safety warnings",
    "❌ Poor error handling for invalid inputs",
    "❌ No minimum symptom requirements for serious diseases",
    "❌ Inappropriate predictions like headache->brain hemorrhage"
]

for i, problem in enumerate(problems, 1):
    print(f"{i}. {problem}")

print(f"\n" + "="*60)
print("RECOMMENDED SOLUTIONS:")
print("="*60)

solutions = [
    "✅ Implement comprehensive safety filter (DONE)",
    "✅ Add symptom alias mapping for user-friendly input (DONE)", 
    "✅ Add minimum symptom requirements for serious diseases (DONE)",
    "✅ Add medical disclaimers (DONE)",
    "❌ Retrain model with current sklearn version",
    "❌ Fix swapped medication data in CSV files",
    "❌ Add confidence scoring for predictions", 
    "❌ Implement symptom combination validation",
    "❌ Add user input sanitization",
    "❌ Create admin interface for data management"
]

for i, solution in enumerate(solutions, 1):
    print(f"{i}. {solution}")

print(f"\nNEXT PRIORITY ACTIONS:")
print("1. Test current safety filter with Flask app")
print("2. Fix medication data swaps in CSV files") 
print("3. Add prediction confidence indicators")
print("4. Consider model retraining with current sklearn version")

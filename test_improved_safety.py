#!/usr/bin/env python3

# Test the improved safety filter
import sys
sys.path.append('.')

from safety_filter import is_dangerous_prediction, get_safe_alternative

print("=== TESTING IMPROVED SAFETY FILTER ===\n")

test_cases = [
    # Original issues
    ("AIDS", ["high_fever"]),
    ("Heart attack", ["chest_pain"]),
    
    # New issues found
    ("Urinary tract infection", ["joint_pain"]),
    ("Urinary tract infection", ["muscle_pain"]),  
    ("Urinary tract infection", ["knee_pain"]),
    ("Paralysis (brain hemorrhage)", ["headache"]),
    ("Drug Reaction", ["stomach_pain"]),
    
    # Cases that should still be allowed
    ("Urinary tract infection", ["burning_micturition"]),  # This makes sense
    ("Arthritis", ["joint_pain"]),  # This would make sense
    ("Cervical spondylosis", ["back_pain"]),  # This makes sense
    ("Common Cold", ["cough"]),  # This makes sense
    
    # Multi-symptom cases that should be allowed
    ("AIDS", ["high_fever", "headache", "fatigue", "weight_loss"]),
    ("Heart attack", ["chest_pain", "fast_heart_rate", "sweating"]),
]

for disease, symptoms in test_cases:
    is_dangerous = is_dangerous_prediction(disease, symptoms)
    if is_dangerous:
        safe_alt = get_safe_alternative(disease, symptoms)
        print(f"❌ {disease:30} + {str(symptoms):25} -> FILTERED to {safe_alt}")
    else:
        print(f"✅ {disease:30} + {str(symptoms):25} -> ALLOWED")

print("\n" + "="*80)
print("SUMMARY:")
print("- Single symptoms for serious diseases: FILTERED")
print("- Inappropriate UTI predictions from joint pain: FILTERED")
print("- Brain hemorrhage from headache: FILTERED")
print("- Multi-symptom serious diseases: ALLOWED")
print("- Common/appropriate single symptoms: ALLOWED")
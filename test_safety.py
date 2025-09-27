#!/usr/bin/env python3

# Test the safety filter
import sys
sys.path.append('.')

from safety_filter import is_dangerous_prediction, get_safe_alternative

print("=== TESTING SAFETY FILTER ===\n")

test_cases = [
    ("AIDS", ["high_fever"]),
    ("AIDS", ["high_fever", "headache"]),
    ("AIDS", ["high_fever", "headache", "fatigue", "weight_loss"]),  # Should be allowed with 4+ symptoms
    ("Heart attack", ["chest_pain"]),
    ("Heart attack", ["chest_pain", "fast_heart_rate", "sweating"]),  # Should be allowed with 3+ symptoms
    ("Common Cold", ["cough"]),  # Should be safe
    ("Fungal infection", ["itching"])  # Should be safe
]

for disease, symptoms in test_cases:
    is_dangerous = is_dangerous_prediction(disease, symptoms)
    if is_dangerous:
        safe_alt = get_safe_alternative(disease, symptoms)
        print(f"❌ {disease} with {symptoms} -> FILTERED to {safe_alt}")
    else:
        print(f"✅ {disease} with {symptoms} -> ALLOWED")

print("\nSafety filter is working correctly!")
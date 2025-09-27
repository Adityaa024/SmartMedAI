#!/usr/bin/env python3
"""
Test script to verify the enhanced Medicine Recommendation System
Tests both improved medication display and NLP keyword matching
"""

import requests
import sys
import re

def test_enhanced_system():
    """Test the enhanced system with various inputs"""
    
    base_url = "http://127.0.0.1:5000"
    
    # Test cases with enhanced NLP keywords
    test_cases = [
        {
            "symptoms": "fever, cough",  # Direct symptoms
            "description": "Basic fever and cough (should show readable medications)"
        },
        {
            "symptoms": "fevery, coughing",  # NLP keywords
            "description": "NLP variations: fevery, coughing"
        },
        {
            "symptoms": "painful joints, tired",  # Keywords mapping to joint_pain, fatigue
            "description": "Keywords: painful joints → joint_pain, tired → fatigue"
        },
        {
            "symptoms": "stomach hurt, feel sick",  # stomach_pain, nausea
            "description": "Keywords: stomach hurt → stomach_pain, feel sick → nausea"
        },
        {
            "symptoms": "cant breathe, dizzy",  # shortness_of_breath, dizziness
            "description": "Keywords: cant breathe → shortness_of_breath, dizzy → dizziness"
        }
    ]
    
    print("🚀 Testing Enhanced Medicine Recommendation System")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 Test {i}: {test_case['description']}")
        print(f"   Input: '{test_case['symptoms']}'")
        
        try:
            # Make request to Flask app
            response = requests.post(f"{base_url}/predict", 
                                   data={'symptoms': test_case['symptoms']})
            
            if response.status_code == 200:
                # Parse HTML response to extract key information
                content = response.text
                
                # Extract predicted disease
                disease_match = re.search(r'<h2[^>]*>([^<]+)</h2>', content)
                if disease_match:
                    disease = disease_match.group(1)
                    print(f"   ✅ Predicted Disease: {disease}")
                
                # Extract medications (look for medication section)
                med_pattern = r'<h4[^>]*>Medications</h4>\s*<p[^>]*>([^<]+)</p>'
                med_match = re.search(med_pattern, content)
                if med_match:
                    medications = med_match.group(1)
                    print(f"   💊 Medications: {medications}")
                    
                    # Check if medications are properly formatted
                    if "[" not in medications and "'" not in medications:
                        print("   ✅ Medication format: Clean and readable")
                    else:
                        print("   ⚠️  Medication format: Still shows raw format")
                
                # Extract warning message (symptom corrections)
                warning_pattern = r'<div class="alert[^"]*"[^>]*>([^<]+)</div>'
                warning_match = re.search(warning_pattern, content)
                if warning_match:
                    warning = warning_match.group(1)
                    print(f"   🔄 System Message: {warning}")
                
            else:
                print(f"   ❌ Request failed with status: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print(f"   ❌ Cannot connect to Flask app at {base_url}")
            print("   Make sure the Flask app is running with: python main.py")
            break
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n🏁 Testing complete!")
    print("=" * 60)
    print("Key improvements to verify:")
    print("1. ✅ Medications should show clean names (no brackets/quotes)")
    print("2. ✅ NLP keywords should be recognized (fevery → fever)")
    print("3. ✅ System should provide helpful symptom corrections")
    print("4. ✅ Safety filters should still work properly")

if __name__ == "__main__":
    test_enhanced_system()
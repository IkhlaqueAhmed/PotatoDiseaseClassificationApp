"""
Treatment Recommendations Database
Provides disease-specific treatment advice for potato diseases
"""

TREATMENT_DATABASE = {
    'Potato___Early_blight': {
        'disease_name': 'Early Blight',
        'scientific_name': 'Alternaria solani',
        'severity': 'Moderate to Severe',
        'description': 'Early blight is a fungal disease that causes dark brown spots with concentric rings on older leaves. It can significantly reduce yields if left untreated.',
        
        'organic_treatments': [
            'Remove and destroy infected leaves immediately',
            'Apply copper-based fungicides (Bordeaux mixture)',
            'Use neem oil spray weekly',
            'Apply baking soda solution (1 tbsp per gallon of water)',
            'Ensure proper plant spacing for air circulation'
        ],
        
        'chemical_treatments': [
            'Chlorothalonil-based fungicides (Daconil)',
            'Mancozeb fungicides',
            'Azoxystrobin (Quadris)',
            'Apply every 7-10 days during wet weather',
            'Rotate fungicide classes to prevent resistance'
        ],
        
        'preventive_measures': [
            'Use disease-resistant potato varieties',
            'Practice crop rotation (3-4 year cycle)',
            'Mulch around plants to prevent soil splash',
            'Water at soil level (avoid wetting foliage)',
            'Remove plant debris at end of season',
            'Maintain proper plant nutrition (avoid excess nitrogen)'
        ],
        
        'when_to_treat': 'Begin treatment at first sign of symptoms or preventively in humid conditions',
        
        'additional_tips': [
            'Early blight is most severe in warm, humid weather',
            'Disease spreads through water splash and wind',
            'Store only healthy tubers to prevent storage rot',
            'Monitor plants regularly for early detection'
        ]
    },
    
    'Potato___Late_blight': {
        'disease_name': 'Late Blight',
        'scientific_name': 'Phytophthora infestans',
        'severity': 'Severe - Highly Destructive',
        'description': 'Late blight is a devastating disease that caused the Irish Potato Famine. It can destroy entire crops within days in favorable conditions. Immediate action is critical.',
        
        'organic_treatments': [
            '⚠️ Organic controls are LIMITED - act immediately!',
            'Remove and burn infected plants entirely',
            'Apply copper fungicides at first sign',
            'Use Bacillus subtilis biological fungicides',
            'Destroy infected tubers (do not compost)',
            'Harvest healthy potatoes immediately if possible'
        ],
        
        'chemical_treatments': [
            'Metalaxyl + Mancozeb (Ridomil Gold)',
            'Cymoxanil (Curzate)',
            'Dimethomorph (Forum)',
            'Fluazinam (Omega)',
            'Apply every 5-7 days in conducive weather',
            '⚠️ Critical: Start treatment BEFORE symptoms appear in high-risk periods'
        ],
        
        'preventive_measures': [
            'Plant certified disease-free seed potatoes',
            'Use resistant varieties (e.g., Defender, Sarpo Mira)',
            'Avoid overhead irrigation',
            'Hill up soil to prevent tuber infection',
            'Monitor weather forecasts (disease spreads in cool, wet conditions)',
            'Remove volunteer potatoes from previous crops',
            'Create physical barriers between potato fields'
        ],
        
        'when_to_treat': '⚠️ URGENT: Treat immediately upon detection. Preventive spraying is recommended in wet, cool weather.',
        
        'additional_tips': [
            'Late blight can spread to nearby tomato plants',
            'Disease thrives at 60-70°F (15-21°C) with high humidity',
            'Spores can travel several miles on wind',
            'Check weather-based disease forecasting systems',
            'This is a QUARANTINE disease in some regions - report to authorities',
            'Do NOT save seed from infected crops'
        ]
    },
    
    'Potato___healthy': {
        'disease_name': 'Healthy Plant',
        'scientific_name': 'N/A',
        'severity': 'None - Plant is Healthy',
        'description': 'Great news! Your potato plant appears healthy with no signs of disease. Continue with good agricultural practices to maintain plant health.',
        
        'organic_treatments': [
            'No treatment needed - plant is healthy!',
            'Continue regular monitoring',
            'Maintain current care practices'
        ],
        
        'chemical_treatments': [
            'No chemical treatment necessary',
            'Avoid unnecessary pesticide applications',
            'Consider preventive sprays only in high-risk periods'
        ],
        
        'preventive_measures': [
            'Maintain consistent watering schedule',
            'Ensure adequate nutrition (NPK balanced fertilizer)',
            'Monitor for early signs of stress or disease',
            'Practice crop rotation',
            'Keep area weed-free to reduce pest habitat',
            'Mulch to conserve moisture and prevent soil splash',
            'Inspect plants weekly for any changes'
        ],
        
        'when_to_treat': 'No treatment needed. Maintain preventive care and monitoring.',
        
        'additional_tips': [
            'Healthy plants start with quality seed potatoes',
            'Proper spacing improves air circulation',
            'Avoid working with plants when wet (spreads disease)',
            'Scout for pests like Colorado potato beetle',
            'Maintain soil pH between 5.0-6.5 for optimal growth',
            'Consider companion planting (marigolds, horseradish)'
        ]
    }
}


def get_treatment_recommendations(disease_class):
   
    return TREATMENT_DATABASE.get(disease_class, None)


def format_treatment_for_display(disease_class):
 
    treatment = get_treatment_recommendations(disease_class)
    
    if not treatment:
        return "<p>No treatment information available for this disease class.</p>"
    
    return treatment

"""
Translation module for multilingual UI support.
Contains all UI text translations.
"""
from typing import Dict, Any


TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        # Header
        "app_title": "Mun-Echarikkai",
        "app_subtitle": "AI-Powered Rural Risk Intelligence System",
        
        # Sidebar
        "settings": "Settings",
        "language": "Language",
        "about": "About",
        "about_text": """Mun-Echarikkai helps farmers assess agricultural risks using:
- 🤖 AI-powered analysis
- 🌦️ Real-time weather data
- 📊 Market intelligence
- 💡 Actionable recommendations""",
        "reset_app": "Reset Application",
        
        # Input Stage
        "step1_title": "Step 1: Describe Your Agricultural Plan",
        "tip_label": "Tip:",
        "tip_text": "Provide details about your crop, location, irrigation, and any concerns for better assessment.",
        "view_examples": "View Example Queries",
        "input_label": "Enter your agricultural concern or plan:",
        "input_placeholder": "Example: I want to plant rice in 2 acres near Salem with irrigation. I have taken a loan for seeds.",
        "input_help": "Describe your farming plan, location, crop, irrigation status, and any concerns",
        "analyze_button": "Analyze Risk",
        "analyze_tooltip": "Process your query and generate risk assessment",
        "clear_button": "Clear",
        "clear_tooltip": "Clear the form and start over",
        "help_button": "Help",
        "help_tooltip": "Show usage instructions",
        "help_text": """**How to use:**
1. Describe your farming plan
2. Include crop, location, and irrigation details
3. Mention any concerns or questions
4. Click 'Analyze Risk' to proceed""",
        "enter_plan_warning": "Please enter your agricultural plan.",
        "processing": "Processing your query...",
        "success_processed": "Query processed successfully!",
        "error_processing": "Error processing query:",
        "error_details": "Error Details",
        
        # Questions Stage
        "step2_title": "Step 2: Additional Information",
        "note_label": "Note:",
        "note_text": "We need a few more details to provide accurate risk assessment. You can skip if you prefer.",
        "questions_to_answer": "Questions to answer:",
        "question_of": "Question {current} of {total}",
        "provide_detail": "Provide as much detail as possible",
        "skip_questions": "Skip Questions",
        "skip_tooltip": "Skip additional questions and proceed with available information",
        "submit_answers": "Submit Answers",
        "submit_tooltip": "Submit your answers for detailed risk assessment",
        "questions_answered": "{answered} out of {total} questions answered!",
        
        # Results Stage
        "assessment_complete": "Risk Assessment Complete!",
        "assessment_ready": "Your comprehensive agricultural risk analysis is ready.",
        "risk_overview": "Risk Overview",
        "overall_risk": "Overall Risk",
        "confidence": "Confidence",
        "analysis_quality": "Analysis Quality",
        "risk_types": "Risk Types",
        "identified": "Identified",
        "actions": "Actions",
        "recommendations": "Recommendations",
        "detailed_info": "Detailed Information",
        "context_tab": "Context",
        "weather_tab": "Weather",
        "market_tab": "Market",
        "no_context": "No context information extracted",
        "temperature": "Temperature",
        "humidity": "Humidity",
        "wind_speed": "Wind Speed",
        "precipitation": "Precipitation",
        "conditions": "Conditions",
        "weather_unavailable": "Weather data unavailable",
        "market_indicators": "Market Indicators",
        "demand": "Demand",
        "price_range": "Price Range",
        "season": "Season",
        "crop_requirements": "Crop Requirements",
        "water_need": "Water Need",
        "optimal_temp": "Optimal Temp",
        "common_pests": "Common Pests:",
        "common_diseases": "Common Diseases:",
        "market_unavailable": "Market data unavailable",
        "risk_categories": "Identified Risk Categories",
        "no_risks": "No specific risks identified",
        "high_priority": "High Priority Risks",
        "no_high_risks": "No high-priority risks identified",
        "medium_priority": "Medium Priority Risks",
        "no_medium_risks": "No medium-priority risks identified",
        "recommended_actions": "Recommended Actions",
        "no_recommendations": "No specific recommendations available",
        "assumptions": "Assumptions Made",
        "view_assumptions": "View assumptions",
        "full_assessment": "View Full Assessment",
        "no_response": "No response available",
        "back_to_input": "Back to Input",
        "back_tooltip": "Return to input stage to modify your query",
        "new_assessment": "New Assessment",
        "new_tooltip": "Start a completely new risk assessment",
        "reset_app": "Reset Application",
        "reset_tooltip": "Clear all data and return to start (keeps language selection)",
        "generating_assessment": "Generating comprehensive risk assessment...",
        "error_generating": "Error generating assessment:",
        
        # Risk Levels
        "low_risk": "Low Risk",
        "moderate_risk": "Moderate Risk",
        "high_risk": "High Risk",
        "critical_risk": "Critical Risk",
        
        # Risk Categories
        "weather_risk": "Weather Risk",
        "resource_risk": "Resource Risk",
        "market_risk": "Market Risk",
        "financial_risk": "Financial Risk",
        "operational_risk": "Operational Risk",
        "general_risk": "General Risk",
    },
    
    "ta": {
        # Header
        "app_title": "முன்-எச்சரிக்கை",
        "app_subtitle": "செயற்கை நுண்ணறிவு சார்ந்த கிராமப்புற இடர் அறிவுத் தொகுப்பு",
        
        # Sidebar
        "settings": "அமைப்புகள்",
        "language": "மொழி",
        "about": "பற்றி",
        "about_text": """முன்-எச்சரிக்கை விவசாயிகளுக்கு உதவுகிறது:
- 🤖 செயற்கை நுண்ணறிவு பகுப்பாய்வு
- 🌦️ நேரடி வானிலை தரவு
- 📊 சந்தை நுண்ணறிவு
- 💡 செயல்படுத்தக்கூடிய பரிந்துரைகள்""",
        "reset_app": "பயன்பாட்டை மீட்டமை",
        
        # Input Stage
        "step1_title": "படி 1: உங்கள் விவசாயத் திட்டத்தை விவரிக்கவும்",
        "tip_label": "குறிப்பு:",
        "tip_text": "சிறந்த மதிப்பீட்டிற்கு உங்கள் பயிர், இடம், நீர்ப்பாசனம் மற்றும் கவலைகள் பற்றிய விவரங்களை வழங்கவும்.",
        "view_examples": "எடுத்துக்காட்டு வினவல்களைக் காண்க",
        "input_label": "உங்கள் விவசாய கவலை அல்லது திட்டத்தை உள்ளிடவும்:",
        "input_placeholder": "எடுத்துக்காட்டு: நான் சேலத்திற்கு அருகில் 2 ஏக்கரில் நெல் பயிரிட விரும்புகிறேன். விதைகளுக்கு கடன் வாங்கியுள்ளேன்.",
        "input_help": "உங்கள் விவசாயத் திட்டம், இடம், பயிர், நீர்ப்பாசன நிலை மற்றும் கவலைகளை விவரிக்கவும்",
        "analyze_button": "இடரை பகுப்பாய்வு செய்",
        "analyze_tooltip": "உங்கள் வினவலை செயலாக்கி இடர் மதிப்பீட்டை உருவாக்கவும்",
        "clear_button": "அழி",
        "clear_tooltip": "படிவத்தை அழித்து மீண்டும் தொடங்கவும்",
        "help_button": "உதவி",
        "help_tooltip": "பயன்பாட்டு வழிமுறைகளைக் காட்டு",
        "help_text": """**எப்படி பயன்படுத்துவது:**
1. உங்கள் விவசாயத் திட்டத்தை விவரிக்கவும்
2. பயிர், இடம் மற்றும் நீர்ப்பாசன விவரங்களைச் சேர்க்கவும்
3. ஏதேனும் கவலைகள் அல்லது கேள்விகளைக் குறிப்பிடவும்
4. தொடர 'இடரை பகுப்பாய்வு செய்' என்பதைக் கிளிக் செய்யவும்""",
        "enter_plan_warning": "தயவுசெய்து உங்கள் விவசாயத் திட்டத்தை உள்ளிடவும்.",
        "processing": "உங்கள் வினவலை செயலாக்குகிறது...",
        "success_processed": "வினவல் வெற்றிகரமாக செயலாக்கப்பட்டது!",
        "error_processing": "வினவலை செயலாக்குவதில் பிழை:",
        "error_details": "பிழை விவரங்கள்",
        
        # Questions Stage
        "step2_title": "படி 2: கூடுதல் தகவல்",
        "note_label": "குறிப்பு:",
        "note_text": "துல்லியமான இடர் மதிப்பீட்டை வழங்க எங்களுக்கு இன்னும் சில விவரங்கள் தேவை. நீங்கள் விரும்பினால் தவிர்க்கலாம்.",
        "questions_to_answer": "பதிலளிக்க வேண்டிய கேள்விகள்:",
        "question_of": "கேள்வி {current} / {total}",
        "provide_detail": "முடிந்தவரை விவரங்களை வழங்கவும்",
        "skip_questions": "கேள்விகளைத் தவிர்",
        "skip_tooltip": "கூடுதல் கேள்விகளைத் தவிர்த்து கிடைக்கும் தகவலுடன் தொடரவும்",
        "submit_answers": "பதில்களைச் சமர்ப்பி",
        "submit_tooltip": "விரிவான இடர் மதிப்பீட்டிற்கு உங்கள் பதில்களைச் சமர்ப்பிக்கவும்",
        "questions_answered": "{total} கேள்விகளில் {answered} பதிலளிக்கப்பட்டன!",
        
        # Results Stage
        "assessment_complete": "இடர் மதிப்பீடு முடிந்தது!",
        "assessment_ready": "உங்கள் விரிவான விவசாய இடர் பகுப்பாய்வு தயார்.",
        "risk_overview": "இடர் மேலோட்டம்",
        "overall_risk": "ஒட்டுமொத்த இடர்",
        "confidence": "நம்பிக்கை",
        "analysis_quality": "பகுப்பாய்வு தரம்",
        "risk_types": "இடர் வகைகள்",
        "identified": "அடையாளம் காணப்பட்டது",
        "actions": "செயல்கள்",
        "recommendations": "பரிந்துரைகள்",
        "detailed_info": "விரிவான தகவல்",
        "context_tab": "சூழல்",
        "weather_tab": "வானிலை",
        "market_tab": "சந்தை",
        "no_context": "சூழல் தகவல் எதுவும் பிரித்தெடுக்கப்படவில்லை",
        "temperature": "வெப்பநிலை",
        "humidity": "ஈரப்பதம்",
        "wind_speed": "காற்றின் வேகம்",
        "precipitation": "மழைப்பொழிவு",
        "conditions": "நிலைமைகள்",
        "weather_unavailable": "வானிலை தரவு கிடைக்கவில்லை",
        "market_indicators": "சந்தை குறிகாட்டிகள்",
        "demand": "தேவை",
        "price_range": "விலை வரம்பு",
        "season": "பருவம்",
        "crop_requirements": "பயிர் தேவைகள்",
        "water_need": "நீர் தேவை",
        "optimal_temp": "உகந்த வெப்பநிலை",
        "common_pests": "பொதுவான பூச்சிகள்:",
        "common_diseases": "பொதுவான நோய்கள்:",
        "market_unavailable": "சந்தை தரவு கிடைக்கவில்லை",
        "risk_categories": "அடையாளம் காணப்பட்ட இடர் வகைகள்",
        "no_risks": "குறிப்பிட்ட இடர்கள் எதுவும் அடையாளம் காணப்படவில்லை",
        "high_priority": "அதிக முன்னுரிமை இடர்கள்",
        "no_high_risks": "அதிக முன்னுரிமை இடர்கள் எதுவும் அடையாளம் காணப்படவில்லை",
        "medium_priority": "நடுத்தர முன்னுரிமை இடர்கள்",
        "no_medium_risks": "நடுத்தர முன்னுரிமை இடர்கள் எதுவும் அடையாளம் காணப்படவில்லை",
        "recommended_actions": "பரிந்துரைக்கப்பட்ட செயல்கள்",
        "no_recommendations": "குறிப்பிட்ட பரிந்துரைகள் எதுவும் கிடைக்கவில்லை",
        "assumptions": "செய்யப்பட்ட அனுமானங்கள்",
        "view_assumptions": "அனுமானங்களைக் காண்க",
        "full_assessment": "முழு மதிப்பீட்டைக் காண்க",
        "no_response": "பதில் எதுவும் கிடைக்கவில்லை",
        "back_to_input": "உள்ளீட்டுக்குத் திரும்பு",
        "back_tooltip": "உங்கள் வினவலை மாற்ற உள்ளீட்டு நிலைக்குத் திரும்பவும்",
        "new_assessment": "புதிய மதிப்பீடு",
        "new_tooltip": "முற்றிலும் புதிய இடர் மதிப்பீட்டைத் தொடங்கவும்",
        "reset_app": "பயன்பாட்டை மீட்டமை",
        "reset_tooltip": "அனைத்து தரவையும் அழித்து தொடக்கத்திற்குத் திரும்பவும் (மொழி தேர்வு பாதுகாக்கப்படும்)",
        "generating_assessment": "விரிவான இடர் மதிப்பீட்டை உருவாக்குகிறது...",
        "error_generating": "மதிப்பீட்டை உருவாக்குவதில் பிழை:",
        
        # Risk Levels
        "low_risk": "குறைந்த இடர்",
        "moderate_risk": "மிதமான இடர்",
        "high_risk": "அதிக இடர்",
        "critical_risk": "முக்கியமான இடர்",
        
        # Risk Categories
        "weather_risk": "வானிலை இடர்",
        "resource_risk": "வள இடர்",
        "market_risk": "சந்தை இடர்",
        "financial_risk": "நிதி இடர்",
        "operational_risk": "செயல்பாட்டு இடர்",
        "general_risk": "பொது இடர்",
    },
    
    "hi": {
        # Header
        "app_title": "मुन-एचारिक्कई",
        "app_subtitle": "एआई-संचालित ग्रामीण जोखिम बुद्धिमत्ता प्रणाली",
        
        # Sidebar
        "settings": "सेटिंग्स",
        "language": "भाषा",
        "about": "के बारे में",
        "about_text": """मुन-एचारिक्कई किसानों की मदद करता है:
- 🤖 एआई-संचालित विश्लेषण
- 🌦️ वास्तविक समय मौसम डेटा
- 📊 बाजार खुफिया
- 💡 कार्रवाई योग्य सिफारिशें""",
        "reset_app": "एप्लिकेशन रीसेट करें",
        
        # Input Stage
        "step1_title": "चरण 1: अपनी कृषि योजना का वर्णन करें",
        "tip_label": "सुझाव:",
        "tip_text": "बेहतर मूल्यांकन के लिए अपनी फसल, स्थान, सिंचाई और किसी भी चिंता के बारे में विवरण प्रदान करें।",
        "view_examples": "उदाहरण प्रश्न देखें",
        "input_label": "अपनी कृषि चिंता या योजना दर्ज करें:",
        "input_placeholder": "उदाहरण: मैं सेलम के पास 2 एकड़ में सिंचाई के साथ धान लगाना चाहता हूं। मैंने बीज के लिए ऋण लिया है।",
        "input_help": "अपनी खेती की योजना, स्थान, फसल, सिंचाई स्थिति और चिंताओं का वर्णन करें",
        "analyze_button": "जोखिम का विश्लेषण करें",
        "analyze_tooltip": "अपनी क्वेरी संसाधित करें और जोखिम मूल्यांकन उत्पन्न करें",
        "clear_button": "साफ़ करें",
        "clear_tooltip": "फॉर्म साफ़ करें और फिर से शुरू करें",
        "help_button": "मदद",
        "help_tooltip": "उपयोग निर्देश दिखाएं",
        "help_text": """**कैसे उपयोग करें:**
1. अपनी खेती की योजना का वर्णन करें
2. फसल, स्थान और सिंचाई विवरण शामिल करें
3. किसी भी चिंता या प्रश्न का उल्लेख करें
4. आगे बढ़ने के लिए 'जोखिम का विश्लेषण करें' पर क्लिक करें""",
        "enter_plan_warning": "कृपया अपनी कृषि योजना दर्ज करें।",
        "processing": "आपकी क्वेरी संसाधित की जा रही है...",
        "success_processed": "क्वेरी सफलतापूर्वक संसाधित हुई!",
        "error_processing": "क्वेरी संसाधित करने में त्रुटि:",
        "error_details": "त्रुटि विवरण",
        
        # Questions Stage
        "step2_title": "चरण 2: अतिरिक्त जानकारी",
        "note_label": "नोट:",
        "note_text": "सटीक जोखिम मूल्यांकन प्रदान करने के लिए हमें कुछ और विवरण चाहिए। यदि आप चाहें तो छोड़ सकते हैं।",
        "questions_to_answer": "उत्तर देने के लिए प्रश्न:",
        "question_of": "प्रश्न {current} / {total}",
        "provide_detail": "जितना संभव हो उतना विवरण प्रदान करें",
        "skip_questions": "प्रश्न छोड़ें",
        "skip_tooltip": "अतिरिक्त प्रश्न छोड़ें और उपलब्ध जानकारी के साथ आगे बढ़ें",
        "submit_answers": "उत्तर जमा करें",
        "submit_tooltip": "विस्तृत जोखिम मूल्यांकन के लिए अपने उत्तर जमा करें",
        "questions_answered": "{total} में से {answered} प्रश्नों का उत्तर दिया गया!",
        
        # Results Stage
        "assessment_complete": "जोखिम मूल्यांकन पूर्ण!",
        "assessment_ready": "आपका व्यापक कृषि जोखिम विश्लेषण तैयार है।",
        "risk_overview": "जोखिम अवलोकन",
        "overall_risk": "समग्र जोखिम",
        "confidence": "विश्वास",
        "analysis_quality": "विश्लेषण गुणवत्ता",
        "risk_types": "जोखिम प्रकार",
        "identified": "पहचाने गए",
        "actions": "कार्रवाई",
        "recommendations": "सिफारिशें",
        "detailed_info": "विस्तृत जानकारी",
        "context_tab": "संदर्भ",
        "weather_tab": "मौसम",
        "market_tab": "बाजार",
        "no_context": "कोई संदर्भ जानकारी निकाली नहीं गई",
        "temperature": "तापमान",
        "humidity": "आर्द्रता",
        "wind_speed": "हवा की गति",
        "precipitation": "वर्षा",
        "conditions": "स्थितियां",
        "weather_unavailable": "मौसम डेटा उपलब्ध नहीं",
        "market_indicators": "बाजार संकेतक",
        "demand": "मांग",
        "price_range": "मूल्य सीमा",
        "season": "मौसम",
        "crop_requirements": "फसल आवश्यकताएं",
        "water_need": "पानी की जरूरत",
        "optimal_temp": "इष्टतम तापमान",
        "common_pests": "सामान्य कीट:",
        "common_diseases": "सामान्य रोग:",
        "market_unavailable": "बाजार डेटा उपलब्ध नहीं",
        "risk_categories": "पहचाने गए जोखिम श्रेणियां",
        "no_risks": "कोई विशिष्ट जोखिम पहचाना नहीं गया",
        "high_priority": "उच्च प्राथमिकता जोखिम",
        "no_high_risks": "कोई उच्च प्राथमिकता जोखिम पहचाना नहीं गया",
        "medium_priority": "मध्यम प्राथमिकता जोखिम",
        "no_medium_risks": "कोई मध्यम प्राथमिकता जोखिम पहचाना नहीं गया",
        "recommended_actions": "अनुशंसित कार्रवाई",
        "no_recommendations": "कोई विशिष्ट सिफारिश उपलब्ध नहीं",
        "assumptions": "की गई धारणाएं",
        "view_assumptions": "धारणाएं देखें",
        "full_assessment": "पूर्ण मूल्यांकन देखें",
        "no_response": "कोई प्रतिक्रिया उपलब्ध नहीं",
        "back_to_input": "इनपुट पर वापस जाएं",
        "back_tooltip": "अपनी क्वेरी संशोधित करने के लिए इनपुट चरण पर लौटें",
        "new_assessment": "नया मूल्यांकन",
        "new_tooltip": "पूरी तरह से नया जोखिम मूल्यांकन शुरू करें",
        "reset_app": "एप्लिकेशन रीसेट करें",
        "reset_tooltip": "सभी डेटा साफ़ करें और शुरुआत में लौटें (भाषा चयन बना रहता है)",
        "generating_assessment": "व्यापक जोखिम मूल्यांकन उत्पन्न कर रहा है...",
        "error_generating": "मूल्यांकन उत्पन्न करने में त्रुटि:",
        
        # Risk Levels
        "low_risk": "कम जोखिम",
        "moderate_risk": "मध्यम जोखिम",
        "high_risk": "उच्च जोखिम",
        "critical_risk": "गंभीर जोखिम",
        
        # Risk Categories
        "weather_risk": "मौसम जोखिम",
        "resource_risk": "संसाधन जोखिम",
        "market_risk": "बाजार जोखिम",
        "financial_risk": "वित्तीय जोखिम",
        "operational_risk": "परिचालन जोखिम",
        "general_risk": "सामान्य जोखिम",
    }
}


def get_text(key: str, language: str = "en", **kwargs) -> str:
    """
    Get translated text for given key and language.
    
    Args:
        key: Translation key
        language: Language code (en, ta, hi)
        **kwargs: Format arguments for string formatting
    
    Returns:
        Translated text
    """
    # Get translation or fallback to English
    text = TRANSLATIONS.get(language, {}).get(key, TRANSLATIONS["en"].get(key, key))
    
    # Format with kwargs if provided
    if kwargs:
        try:
            text = text.format(**kwargs)
        except KeyError:
            pass  # Return unformatted if keys don't match
    
    return text

class LocalTamilModel:
    def __init__(self):
        print("🔹 Initializing QA system...")
        # Predefined QA pairs in both English and Tamil
        self.qa_database = {
            "en": {
                "What is photosynthesis?": "Photosynthesis is the process by which plants convert sunlight, water, and carbon dioxide into glucose and oxygen. It's like a plant's way of making its own food using sunlight as energy!",
                "Explain Newton's first law": "Newton's First Law states that an object will stay at rest or keep moving in a straight line unless another force acts on it. Think of a ball - it won't start rolling by itself, and once rolling, it won't stop unless something stops it!",
                "What is the water cycle?": "The water cycle is the continuous movement of water on Earth. Water evaporates from oceans and lakes, forms clouds, falls as rain or snow, and flows back to the ocean through rivers. It's like Earth's giant water recycling system!",
                "How do we solve basic equations?": "To solve basic equations, follow these steps: 1) Get all variables on one side and numbers on the other, 2) Use opposite operations to isolate the variable, 3) Check your answer. Remember, what you do to one side, you must do to the other!",
                "What causes seasons?": "Seasons are caused by Earth's tilted axis as it orbits the Sun. When your part of Earth is tilted toward the Sun, you get summer. When it's tilted away, you get winter. That's why different parts of Earth have different seasons at the same time!"
            },
            "ta": {
                "ஒளிச்சேர்க்கை என்றால் என்ன?": "ஒளிச்சேர்க்கை என்பது தாவரங்கள் சூரிய ஒளி, நீர் மற்றும் கார்பன் டை ஆக்சைடை பயன்படுத்தி குளுக்கோஸ் மற்றும் ஆக்சிஜனை உருவாக்கும் செயல்முறை. இது தாவரங்கள் சூரிய ஒளியை ஆற்றலாகப் பயன்படுத்தி தனது உணவை தயாரிக்கும் முறை!",
                "நியூட்டனின் முதல் விதியை விளக்குங்கள்": "நியூட்டனின் முதல் விதி: ஒரு பொருள் வேறு விசை தாக்காத வரை ஓய்வு நிலையில் இருக்கும் அல்லது நேர்கோட்டில் சீரான இயக்கத்தில் தொடரும். பந்து போன்றது - அது தானாக உருள ஆரம்பிக்காது, மற்றும் உருளும்போது, ஏதாவது நிறுத்தாவிட்டால் நிற்காது!",
                "நீர் சுழற்சி என்றால் என்ன?": "நீர் சுழற்சி என்பது பூமியில் நீரின் தொடர்ச்சியான இயக்கம். கடல்கள் மற்றும் ஏரிகளில் இருந்து நீர் ஆவியாகி, மேகங்களை உருவாக்கி, மழை அல்லது பனியாக பொழிந்து, ஆறுகள் வழியாக கடலுக்குத் திரும்புகிறது. இது பூமியின் பெரிய நீர் மறுசுழற்சி அமைப்பு போன்றது!",
                "அடிப்படை சமன்பாடுகளை எவ்வாறு தீர்ப்பது?": "அடிப்படை சமன்பாடுகளைத் தீர்க்க இந்த படிகளைப் பின்பற்றவும்: 1) எல்லா மாறிகளையும் ஒரு பக்கம், எண்களை மறு பக்கம் கொண்டு வரவும், 2) மாறியைத் தனிமைப்படுத்த எதிர் செயல்பாடுகளைப் பயன்படுத்தவும், 3) உங்கள் விடையைச் சரிபார்க்கவும். ஒரு பக்கம் செய்வதை, மறு பக்கமும் செய்ய வேண்டும்!",
                "பருவகாலங்கள் ஏற்படுவது ஏன்?": "பூமி சூரியனைச் சுற்றி வரும்போது அதன் சாய்ந்த அச்சினால் பருவகாலங்கள் ஏற்படுகின்றன. பூமியின் உங்கள் பகுதி சூரியனை நோக்கி சாய்ந்திருக்கும்போது, கோடை காலம் கிடைக்கிறது. அது விலகி இருக்கும்போது, குளிர்காலம் கிடைக்கிறது. அதனால்தான் பூமியின் வெவ்வேறு பகுதிகளில் ஒரே நேரத்தில் வெவ்வேறு பருவங்கள் இருக்கின்றன!"
            }
        }
        print("✅ QA system ready!")
    def query(self, prompt: str, language: str = "en") -> str:
        """Get answer for a question in English or Tamil."""
        try:
            # Normalize the prompt by removing extra spaces
            normalized_prompt = prompt.strip()
            
            # Get the appropriate QA database based on language
            qa_db = self.qa_database.get(language, self.qa_database["en"])
            
            # Try to find an exact match first
            if normalized_prompt in qa_db:
                return qa_db[normalized_prompt]
            
            # If no exact match, try case-insensitive match
            normalized_prompt_lower = normalized_prompt.lower()
            for question, answer in qa_db.items():
                if question.lower() == normalized_prompt_lower:
                    return answer
            
            # If still no match, try to find similar questions
            best_match = None
            best_score = 0
            
            prompt_words = set(normalized_prompt_lower.split())
            for question, answer in qa_db.items():
                question_words = set(question.lower().split())
                # Count common words
                common_words = prompt_words.intersection(question_words)
                score = len(common_words) / max(len(prompt_words), len(question_words))
                
                if score > best_score and score > 0.3:  # Threshold for similarity
                    best_score = score
                    best_match = answer
            
            if best_match:
                return best_match
                
            # If no good match found, return a generic response
            if language == "ta":
                return "மன்னிக்கவும், இந்தக் கேள்விக்கு எனக்கு பதில் தெரியவில்லை. வேறு கேள்வியைக் கேளுங்கள்."
            else:
                return "I'm sorry, I don't have a specific answer for that question. Please try asking another question."
                
        except Exception as e:
            print(f"Error generating response: {str(e)}")
            if language == "ta":
                return "மன்னிக்கவும், ஒரு தொழில்நுட்ப பிரச்சனை ஏற்பட்டது. மீண்டும் முயற்சிக்கவும்."
            else:
                return "I apologize, but I encountered a technical error. Please try again."

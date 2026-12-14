from ai_engine import ask_ai

def recommend_crop(soil, season, water, location, language):
    question = f"""
Suggest suitable crop options for an Indian farmer using the details below.
Location: {location}
Soil type: {soil}
Growing season: {season}
Water availability: {water}

Give possible options, explain why they may fit, and list what the farmer
should verify locally before choosing. Do not guarantee yield or profit.
"""
    return ask_ai(question, language)

from ai_engine import ask_ai

def get_irrigation_advice(crop, soil, growth_stage, weather, language):
    question = f"""
Provide general irrigation guidance for an Indian farmer.
Crop: {crop}
Soil: {soil}
Growth stage: {growth_stage}
Weather or rainfall reported by farmer: {weather}

Explain how to assess watering needs, factors affecting water demand,
signs of overwatering/underwatering, and water conservation.
Do not invent a forecast or exact schedule without sufficient data.
"""
    return ask_ai(question, language)

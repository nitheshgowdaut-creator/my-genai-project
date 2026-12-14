from ai_engine import ask_ai

def analyze_crop_image(image, crop_name, symptoms, language):
    question = f"""
Review this crop photograph as a preliminary farming assistant.
Crop name: {crop_name or "Not provided"}
Symptoms reported: {symptoms or "Not provided"}

Describe only visible signs, list possible causes rather than a certain
diagnosis, and suggest safe next steps. Do not prescribe pesticide doses.
Recommend a local agricultural expert if the problem is serious.
"""
    return ask_ai(question, language, image=image)

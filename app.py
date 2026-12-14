import streamlit as st
from ai_engine import ask_ai
from modules.crop_recommendation import recommend_crop
from modules.disease_detection import analyze_crop_image
from modules.irrigation import get_irrigation_advice

st.set_page_config(page_title="KrishiMitra AI", page_icon="🌱", layout="wide")
st.title("🌱 KrishiMitra AI")
st.subheader("Your Generative AI Farming Assistant")
st.write("Accessible farming information through conversational AI.")

language = st.sidebar.selectbox("Preferred Language", ["English", "Kannada"])
feature = st.sidebar.radio("Choose a Feature", [
    "AI Farming Chatbot", "Crop Recommendation", "Crop Disease Assistant",
    "Irrigation Guidance", "Government Scheme Information"
])

if feature == "AI Farming Chatbot":
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    prompt = st.chat_input("Ask your farming question...")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Preparing farming guidance..."):
                answer = ask_ai(prompt, language)
            st.markdown(answer)
        st.session_state.chat_history.append({"role": "assistant", "content": answer})
    if st.button("Clear Conversation"):
        st.session_state.chat_history = []
        st.rerun()

elif feature == "Crop Recommendation":
    st.header("Crop Recommendation")
    location = st.text_input("Village / District / State")
    soil = st.selectbox("Soil Type", [
        "Red soil", "Black soil", "Alluvial soil", "Sandy soil", "Clay soil", "Unknown"
    ])
    season = st.selectbox("Growing Season", [
        "Kharif", "Rabi", "Summer", "Year-round / perennial", "Not sure"
    ])
    water = st.selectbox("Water Availability", [
        "Good irrigation", "Limited irrigation", "Rain-fed", "Unknown"
    ])
    if st.button("Recommend Crops"):
        if not location.strip():
            st.warning("Enter your location first.")
        else:
            with st.spinner("Analyzing farming conditions..."):
                result = recommend_crop(soil, season, water, location, language)
            st.markdown("### Recommendations")
            st.write(result)

elif feature == "Crop Disease Assistant":
    st.header("Crop Disease Assistant")
    crop_name = st.text_input("Crop Name", placeholder="Example: Tomato")
    symptoms = st.text_area("Describe symptoms", placeholder="Yellow leaves with brown spots")
    image_file = st.file_uploader("Upload crop photograph", type=["jpg", "jpeg", "png"])
    if image_file:
        from PIL import Image
        image = Image.open(image_file)
        st.image(image, caption="Uploaded crop photograph", use_container_width=True)
        if st.button("Analyze Crop"):
            if not crop_name.strip():
                st.warning("Enter the crop name.")
            else:
                with st.spinner("Analyzing crop symptoms..."):
                    result = analyze_crop_image(image, crop_name, symptoms, language)
                st.markdown("### AI Analysis")
                st.write(result)
    else:
        st.info("Upload a crop photograph to begin.")

elif feature == "Irrigation Guidance":
    st.header("Irrigation Guidance")
    crop = st.text_input("Crop Name", placeholder="Example: Paddy")
    soil = st.selectbox("Soil Type", [
        "Red soil", "Black soil", "Sandy soil", "Clay soil", "Other / Unknown"
    ], key="irrigation_soil")
    stage = st.selectbox("Growth Stage", [
        "Seedling", "Vegetative", "Flowering", "Fruit development", "Maturity", "Unknown"
    ])
    weather = st.text_area("Weather or recent rainfall",
                           placeholder="Hot weather, no rain for 5 days")
    if st.button("Get Irrigation Advice"):
        if not crop.strip():
            st.warning("Enter the crop name.")
        else:
            with st.spinner("Preparing irrigation guidance..."):
                result = get_irrigation_advice(crop, soil, stage, weather, language)
            st.markdown("### Irrigation Advice")
            st.write(result)

elif feature == "Government Scheme Information":
    st.header("Government Scheme Information")
    location = st.text_input("State / District", placeholder="Karnataka, Bengaluru Rural")
    question = st.text_area("What would you like to know?",
                            placeholder="What documents are needed for a subsidy?")
    if st.button("Get Scheme Information"):
        if not location.strip() or not question.strip():
            st.warning("Enter your location and question.")
        else:
            prompt = f"""
Help an Indian farmer understand agricultural schemes.
Location: {location}
Question: {question}
Do not invent scheme names, eligibility, benefits, deadlines, or links.
Explain which details need checking with the official department.
"""
            with st.spinner("Preparing information..."):
                result = ask_ai(prompt, language)
            st.markdown("### Scheme Guidance")
            st.write(result)

st.divider()
st.caption("KrishiMitra AI | Hackathon prototype. AI guidance can be inaccurate. "
           "Verify important decisions with local experts.")

import streamlit as st 
from tips import vehicle_tips   
from llm_handler import get_llm_response  

# ------------------- DIY REPAIR GUIDES -------------------
diy_guides = {
    "tyre change": ["1. Park on flat surface...", "2. Use a jack...", "..."],
    "battery replacement": ["1. Turn off engine...", "..."],
    "wiper change": ["1. Lift wiper arm...", "..."],
    "adding coolant": ["1. Ensure engine is cool...", "..."]
}

# ------------------- EMERGENCY TIPS -------------------
emergency_tips = {
    "flat tire": "🚨 Flat tire: Park safely, use the spare wheel, tighten bolts.",
    "overheating": "🚨 Engine overheating: Stop, wait for engine to cool, check coolant.",
    "dead battery": "🚨 Dead battery: Try jump-starting or call roadside assistance.",
    "won’t start": "🚨 Vehicle won’t start: Check battery and fuel level first."
}

# ------------------- PAGE CONFIG -------------------
st.set_page_config(page_title="Vehicle Maintenance Assist Chatbot", page_icon="🏍️")

# ------------------- APP TITLE -------------------
st.title("Vehicle Maintenance Assist Chatbot 🏍️")
st.write("Chatbot for vehicle maintenance, DIY repairs, and emergency guidance.")

# ------------------- RESPONSE FUNCTION -------------------
def get_response(user_input, context=""):
    """
    Returns a response based on:
    1. Local tips
    2. DIY guides
    3. LLM with provided context (problem_type + vehicle info)
    """
    user_input_lower = user_input.lower()
    # Local vehicle tips
    for key, tip in vehicle_tips.items():
        if key in user_input_lower:
            return tip
    # DIY guides
    for key, steps in diy_guides.items():
        if key in user_input_lower:
            return "\n".join(steps)
    # LLM query
    return get_llm_response(user_input, context)

# ------------------- SIDEBAR -------------------
with st.sidebar:
    st.header("🚗 Vehicle Details")
    vehicle_type = st.selectbox("Select Vehicle Type", ["", "Car🏎️", "Bike🏍️"])
    if vehicle_type == "Car🏎️":
        fuel_type = st.selectbox("Fuel Type", ["", "Petrol", "Diesel", "EV", "CNG"])
    elif vehicle_type == "Bike🏍️":
        fuel_type = st.selectbox("Fuel Type", ["", "Petrol", "EV"])
    else:
        fuel_type = None
    mileage = st.text_input("Mileage (in kmpl)")
    year_of_purchase = st.number_input("Year of Purchase", min_value=1990, max_value=2025, step=1)
    problem_type = st.selectbox("Type of Problem", ["", "General Maintenance", "Repair Issue", "Other"])

    # Emergency Help Mode 
    emergency_mode = st.checkbox("🚨 Emergency Help Mode", key="emergency_mode_sidebar")

    # DIY quick access
    st.subheader("🛠️ DIY Repair Guides")
    diy_choice = st.selectbox("Choose a guide", ["", *diy_guides.keys()])
    if diy_choice:
        st.info("📘 Steps for " + diy_choice.capitalize())
        for step in diy_guides[diy_choice]:
            st.write(step)

    # Clear Chat
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.success("Chat history cleared!")

# ------------------- CHAT MEMORY -------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ------------------- MAIN CHAT AREA -------------------
# Emergency Mode
if emergency_mode:
    st.warning("🚨 Emergency Help Mode Activated!")
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    user_emergency_query = st.chat_input("Describe your emergency (e.g., flat tire, overheating)")
    if user_emergency_query:
        query = user_emergency_query.lower()
        response = next((tip for key, tip in emergency_tips.items() if key in query), 
                        "No specific tip found. Call roadside assistance.")
        st.session_state.chat_history.append({"role": "user", "content": user_emergency_query})
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        with st.chat_message("user"): st.write(user_emergency_query)
        with st.chat_message("assistant"): st.write(response)

# Normal Chat
else:
    if not all([vehicle_type, fuel_type, mileage, year_of_purchase, problem_type]):
        st.info("👈 Please fill all vehicle details in the sidebar to start chatting.")
    else:
        st.success(f"Chatbot activated for your {vehicle_type}")
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.write(message["content"])

        user_query = st.chat_input("Type your maintenance query here...")
        if user_query:
            # Combine context for LLM
            context = f"Vehicle Type: {vehicle_type}, Fuel: {fuel_type}, Mileage: {mileage}, Year: {year_of_purchase}, Problem Type: {problem_type}"
            response = get_response(user_query, context)

            st.session_state.chat_history.append({"role": "user", "content": user_query})
            st.session_state.chat_history.append({"role": "assistant", "content": response})

            with st.chat_message("user"): st.write(user_query)
            with st.chat_message("assistant"): st.write(response)

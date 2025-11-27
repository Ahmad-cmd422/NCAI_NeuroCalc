import streamlit as st
from calculators import calculate_nihss, calculate_gcs, calculate_chadsvasc

# --- Header ---
st.title("🏥 NCAI Neuro-Calc")

# --- Sidebar ---
st.sidebar.title("Navigation")
app_mode = st.sidebar.radio("Go to", ["Home", "NIHSS", "GCS", "CHA2DS2-VASc"])

# --- Footer Function ---
def render_footer():
    st.sidebar.markdown("---")
    st.sidebar.markdown("Powered by NeuroCogniAI")

# --- Home Page ---
if app_mode == "Home":
    st.markdown("### Welcome to Neuro-Calc")
    st.write("Select a calculator from the sidebar to begin.")
    st.info("This tool is designed for medical professionals to calculate risk scores efficiently.")

# --- NIHSS Calculator ---
elif app_mode == "NIHSS":
    st.header("NIH Stroke Scale (NIHSS)")
    
    # NIHSS Inputs
    # We need to capture inputs for: Level of Consciousness, Gaze, Visual, Facial Palsy, Motor Arm, Motor Leg, Ataxia, Sensory, Language, Dysarthria, Extinction
    
    col1, col2 = st.columns(2)
    
    with col1:
        loc = st.selectbox("1a. Level of Consciousness", ["0 - Alert", "1 - Not Alert", "2 - Not Alert (Obtunded)", "3 - Coma"])
        loc_questions = st.selectbox("1b. LOC Questions", ["0 - Answers both correctly", "1 - Answers one correctly", "2 - Answers neither correctly"])
        loc_commands = st.selectbox("1c. LOC Commands", ["0 - Performs both tasks correctly", "1 - Performs one task correctly", "2 - Performs neither task correctly"])
        gaze = st.selectbox("2. Best Gaze", ["0 - Normal", "1 - Partial Gaze Palsy", "2 - Forced Deviation"])
        visual = st.selectbox("3. Visual", ["0 - No visual loss", "1 - Partial Hemianopia", "2 - Complete Hemianopia", "3 - Bilateral Hemianopia"])
        facial = st.selectbox("4. Facial Palsy", ["0 - Normal", "1 - Minor Paralysis", "2 - Partial Paralysis", "3 - Complete Paralysis"])
    
    with col2:
        motor_arm_l = st.selectbox("5a. Motor Arm (Left)", ["0 - No Drift", "1 - Drift", "2 - Some effort against gravity", "3 - No effort against gravity", "4 - No movement", "9 - Amputation/Joint fusion"])
        motor_arm_r = st.selectbox("5b. Motor Arm (Right)", ["0 - No Drift", "1 - Drift", "2 - Some effort against gravity", "3 - No effort against gravity", "4 - No movement", "9 - Amputation/Joint fusion"])
        motor_leg_l = st.selectbox("6a. Motor Leg (Left)", ["0 - No Drift", "1 - Drift", "2 - Some effort against gravity", "3 - No effort against gravity", "4 - No movement", "9 - Amputation/Joint fusion"])
        motor_leg_r = st.selectbox("6b. Motor Leg (Right)", ["0 - No Drift", "1 - Drift", "2 - Some effort against gravity", "3 - No effort against gravity", "4 - No movement", "9 - Amputation/Joint fusion"])
        ataxia = st.selectbox("7. Limb Ataxia", ["0 - Absent", "1 - Present in one limb", "2 - Present in two limbs"])
        sensory = st.selectbox("8. Sensory", ["0 - Normal", "1 - Mild-to-moderate loss", "2 - Severe to total loss"])
        language = st.selectbox("9. Best Language", ["0 - No Aphasia", "1 - Mild-to-moderate Aphasia", "2 - Severe Aphasia", "3 - Mute/Global Aphasia"])
        dysarthria = st.selectbox("10. Dysarthria", ["0 - Normal", "1 - Mild-to-moderate", "2 - Severe", "9 - Intubated/Unable"])
        extinction = st.selectbox("11. Extinction/Inattention", ["0 - No Abnormality", "1 - Visual/Tactile/Auditory/Spatial/Personal Inattention", "2 - Profound Hemi-inattention"])

    # Helper to extract score from string "0 - Description"
    def get_score(text):
        try:
            return int(text.split(' - ')[0])
        except:
            return 0

    # Map inputs to dictionary for calculator
    # Note: The prompt asked for specific keys in calculate_nihss, but I implemented it to sum values.
    # So I just need to pass a dictionary of values.
    # I will sum sub-parts (like Motor Arm L+R) or treat them as individual items if the calculator just sums everything.
    # The calculator logic was: total_score = sum(inputs.values())
    # So I can pass all individual fields.
    
    nihss_inputs = {
        '1a. LOC': get_score(loc),
        '1b. LOC Questions': get_score(loc_questions),
        '1c. LOC Commands': get_score(loc_commands),
        '2. Gaze': get_score(gaze),
        '3. Visual': get_score(visual),
        '4. Facial': get_score(facial),
        '5a. Motor Arm Left': get_score(motor_arm_l),
        '5b. Motor Arm Right': get_score(motor_arm_r),
        '6a. Motor Leg Left': get_score(motor_leg_l),
        '6b. Motor Leg Right': get_score(motor_leg_r),
        '7. Ataxia': get_score(ataxia),
        '8. Sensory': get_score(sensory),
        '9. Language': get_score(language),
        '10. Dysarthria': get_score(dysarthria),
        '11. Extinction': get_score(extinction)
    }
    
    # Handle '9' codes (Amputation/Intubated) - usually treated as 0 or untestable?
    # Standard NIHSS: 
    # For Motor: 9 = Amputation (score as 0? or untestable). Usually untestable fields are not included in sum or handled specifically.
    # However, for simplicity in this prompt, I will treat '9' as 0 or filter it out?
    # The prompt said: "Extract the number from the string to calculate the score."
    # If I extract 9, it adds 9 to the score, which is wrong.
    # I should probably treat 9 as 0 for the sum or handle it.
    # Let's assume for this simplified app, we treat 9 as 0 to avoid inflating score, or maybe the user won't select it if they want a score.
    # Actually, let's fix the extraction to handle '9' by mapping it to 0 if it's an exclusion code, OR just let it be and assume the user knows.
    # But wait, 9 in NIHSS usually means "Untestable". If I add 9, the score becomes huge.
    # I'll add a check: if score is 9, treat as 0 for summation purposes in this simplified version.
    
    cleaned_inputs = {}
    for k, v in nihss_inputs.items():
        if v == 9:
            cleaned_inputs[k] = 0
        else:
            cleaned_inputs[k] = v
            
    score, risk = calculate_nihss(cleaned_inputs)
    
    st.markdown("---")
    st.subheader(f"Total Score: {score}")
    
    if "Severe" in risk or "High Risk" in risk:
        st.error(f"Risk Level: {risk}")
    else:
        st.success(f"Risk Level: {risk}")

# --- GCS Calculator ---
elif app_mode == "GCS":
    st.header("Glasgow Coma Scale (GCS)")
    
    eye = st.selectbox("Eye Response", [
        "4 - Spontaneous", 
        "3 - To sound", 
        "2 - To pressure", 
        "1 - None"
    ])
    
    verbal = st.selectbox("Verbal Response", [
        "5 - Oriented", 
        "4 - Confused", 
        "3 - Words", 
        "2 - Sounds", 
        "1 - None"
    ])
    
    motor = st.selectbox("Motor Response", [
        "6 - Obey commands", 
        "5 - Localising", 
        "4 - Normal flexion", 
        "3 - Abnormal flexion", 
        "2 - Extension", 
        "1 - None"
    ])
    
    def get_score(text):
        return int(text.split(' - ')[0])

    score, risk = calculate_gcs(get_score(eye), get_score(verbal), get_score(motor))
    
    st.markdown("---")
    st.subheader(f"Total Score: {score}")
    
    if "Severe" in risk or "High Risk" in risk:
        st.error(f"Risk Level: {risk}")
    else:
        st.success(f"Risk Level: {risk}")

# --- CHA2DS2-VASc Calculator ---
elif app_mode == "CHA2DS2-VASc":
    st.header("CHA2DS2-VASc Score")
    
    age = st.number_input("Age", min_value=0, max_value=120, value=65)
    sex = st.radio("Sex", ["Male", "Female"])
    
    st.markdown("### Medical History")
    chf = st.checkbox("Congestive Heart Failure")
    htn = st.checkbox("Hypertension")
    stroke = st.checkbox("Stroke / TIA / Thromboembolism")
    vasc = st.checkbox("Vascular Disease (MI, PAD, Aortic Plaque)")
    diabetes = st.checkbox("Diabetes")
    
    score, risk = calculate_chadsvasc(
        age=age, 
        sex=sex, 
        chf_history=chf, 
        hypertension=htn, 
        stroke_history=stroke, 
        vascular_disease=vasc, 
        diabetes=diabetes
    )
    
    st.markdown("---")
    st.subheader(f"Total Score: {score}")
    
    if "High Risk" in risk:
        st.error(f"Risk Level: {risk}")
    else:
        st.success(f"Risk Level: {risk}")

render_footer()

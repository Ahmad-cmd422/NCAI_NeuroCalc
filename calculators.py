
def calculate_nihss(inputs):
    """
    Calculates the NIH Stroke Scale (NIHSS) score.
    
    Args:
        inputs (dict): A dictionary where keys are the criteria names and values are the scores (int).
                       Example: {'Level of Consciousness': 0, 'Gaze': 1, ...}
    
    Returns:
        tuple: (total_score, risk_level_string)
    """
    # Standard NIH Stroke Scale criteria are expected in inputs.
    # We assume inputs contains integer scores for each category.
    # Categories: Level of Consciousness, Gaze, Visual, Facial Palsy, Motor Arm, Motor Leg, Ataxia, Sensory, Language, Dysarthria, Extinction
    
    total_score = sum(inputs.values())
    
    if total_score > 20:
        risk_level = "Severe/High Risk"
    else:
        risk_level = "Stable/Low Risk" # Default, though prompt only specified > 20 condition explicitly for "Severe".
        # Prompt says: "If score > 20, mark as 'Severe/High Risk'."
        # It implies other scores are not that, but Phase 3 prompt clarifies:
        # "Otherwise, show a Green Success Message (st.success) saying 'Stable/Low Risk'."
        
    return total_score, risk_level

def calculate_gcs(eye, verbal, motor):
    """
    Calculates the Glasgow Coma Scale (GCS) score.
    
    Args:
        eye (int): Eye Response (1-4)
        verbal (int): Verbal Response (1-5)
        motor (int): Motor Response (1-6)
        
    Returns:
        tuple: (total_score, risk_level_string)
    """
    total_score = eye + verbal + motor
    
    if total_score <= 8:
        risk_level = "Severe/Coma"
    else:
        risk_level = "Stable/Low Risk" 
        
    return total_score, risk_level

def calculate_chadsvasc(age, sex, chf_history, hypertension, stroke_history, vascular_disease, diabetes):
    """
    Calculates the CHA2DS2-VASc score.
    
    Args:
        age (int): Patient's age.
        sex (str): 'Male' or 'Female'.
        chf_history (bool): Congestive Heart Failure history.
        hypertension (bool): Hypertension history.
        stroke_history (bool): Stroke/TIA/Thromboembolism history.
        vascular_disease (bool): Vascular Disease history.
        diabetes (bool): Diabetes history.
        
    Returns:
        tuple: (total_score, risk_level_string)
    """
    score = 0
    
    # C: Congestive Heart Failure (+1)
    if chf_history:
        score += 1
        
    # H: Hypertension (+1)
    if hypertension:
        score += 1
        
    # A2: Age >= 75 (+2)
    if age >= 75:
        score += 2
    # A: Age 65-74 (+1)
    elif 65 <= age <= 74:
        score += 1
        
    # D: Diabetes (+1)
    if diabetes:
        score += 1
        
    # S2: Stroke/TIA/Thromboembolism (+2)
    if stroke_history:
        score += 2
        
    # V: Vascular Disease (+1)
    if vascular_disease:
        score += 1
        
    # Sc: Sex Category (Female +1)
    if sex.lower() == 'female':
        score += 1
        
    # Risk Assessment
    # If score >= 2 (for men) or >= 3 (for women), mark as 'High Risk'.
    is_high_risk = False
    if sex.lower() == 'male':
        if score >= 2:
            is_high_risk = True
    elif sex.lower() == 'female':
        if score >= 3:
            is_high_risk = True
            
    if is_high_risk:
        risk_level = "High Risk"
    else:
        risk_level = "Stable/Low Risk"
        
    return score, risk_level

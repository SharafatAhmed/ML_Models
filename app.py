import streamlit as st

# -------------------------------------------
# PAGE CONFIG
# -------------------------------------------
st.set_page_config(
    page_title="ASD Screening in Toddlers",
    layout="centered"
)

# -------------------------------------------
# CUSTOM CSS STYLING
# -------------------------------------------
st.markdown("""
    <style>
    .header-box {
        background-color: #e8f1ff;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #c8d8ff;
        text-align: center;
        margin-bottom: 20px;
    }
    .header-title {
        font-size: 26px;
        font-weight: 700;
        color: #003366;
        margin-bottom: 5px;
    }
    .header-subtitle {
        font-size: 16px;
        font-weight: 500;
        color: #333;
        margin-top: 0px;
        line-height: 22px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------
# PAGE HEADER
# -------------------------------------------
st.markdown(
    """
    <div class='header-box'>
        <div class='header-title'>
            A Machine Learning Framework for Early Detection of Autism Spectrum Disorder in Toddlers
        </div>
        <div class='header-subtitle'>
            Sharafat Ahmed<br>
            Department of Computer Science and Engineering, East West University
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("### Please answer the following questions based on the toddler:")

# -------------------------------------------
# INPUT SECTION
# -------------------------------------------
st.subheader("Demographic Information")

sex = st.selectbox(
    "Child Sex",
    options=[0, 1],
    format_func=lambda x: "Male" if x == 1 else "Female"
)

st.subheader("Behavioral Screening (Answer: Yes → 1, No → 0)")

questions = {
    "A1: Does the child look at you when you call his/her name?": None,
    "A2: Does the child follow simple instructions?": None,
    "A3: Does the child maintain eye contact?": None,
    "A4: Does the child engage in joint attention activities?": None,
    "A5: Does the child imitate actions during play?": None,
    "A6: Does the child respond emotionally to others?": None,
    "A7: Does the child engage in pretend play?": None,
    "A8: Does the child interact with peers?": None,
    "A9: Does the child show appropriate facial expressions?": None,
    "A10: Does the child initiate social interaction?": None,
}

responses = {}
for q in questions:
    responses[q] = st.radio(
        q, 
        [1, 0],
        horizontal=True,
        label_visibility="visible"
    )

# -------------------------------------------
# APPLY RULE
# -------------------------------------------
if st.button("Predict ASD Risk"):
    total_positive = sum(responses.values())

    st.write("---")
    st.subheader("Screening Result")

    if total_positive >= 3:
        st.markdown("""
        ### **⚠ ASD Likely**
        The child's responses indicate several early behavioral markers 
        commonly associated with Autism Spectrum Disorder.

        **This is not a diagnosis**, but a strong recommendation to seek 
        professional developmental evaluation.
        """)

        st.markdown("""
        **Recommended Next Steps:**
        - Consult a pediatric neurologist or child development specialist  
        - Begin structured social communication observation  
        - Involve the child in guided interactive and communication activities  
        - Early intervention programs may improve developmental outcomes  
        """)

    else:
        st.markdown("""
        ### **✓ ASD Unlikely**
        The child does not meet the observed threshold associated with 
        early ASD behavioral indicators.
        """)

        st.markdown("""
        **Positive Signs:**
        - Social and communication behaviors appear typical  
        - Interaction responses align with normal developmental patterns  

        **General Guidance:**
        - Continue engaging the child in social and language-rich activities  
        - Regular developmental monitoring is still encouraged  
        - Re-screen if new behavioral concerns appear  
        """)

    st.write("---")
    st.write(f"**Score:** {total_positive} out of 10 behavioral indicators")

# -------------------------------------------
# FOOTER
# -------------------------------------------
st.write("""
---
*This tool is a preliminary screening aid and not a clinical diagnostic system.*
""")

import streamlit as st
import pickle

st.set_page_config(page_title="HealthCare Predict", layout="wide")

st.markdown(
    """
    <style>
    .top-brand {
        font-size: 3.2rem;
        font-weight: 800;
        color: #0284c7;
        line-height: 1.1;
        margin-bottom: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="top-brand">🩺 HealthGuard AI</div>', unsafe_allow_html=True
)

_, main_col, _ = st.columns([0.4, 2, 0.6])

with main_col:
    st.title('Health Insurance Premium Prediction')
    st.write("Enter your details below to estimate your insurance premium.")
    model = pickle.load(open('HI_model.pkl','rb'))

    age = st.number_input("Age", min_value=18, max_value=100, value=30, step=1)
    gender = st.radio("Gender", options=["male", "female"], horizontal=True)
    bmi = st.slider("BMI", min_value=10.0, max_value=60.0, value=25.0, step=0.1)
    children = st.pills("Number of Children", options=[0, 1, 2, 3, 4, 5], default=0)
    smoker = st.segmented_control(
        "Do you smoke?", options=["no", "yes"], default="no")

    if st.button("Check Cost", type="primary"):
        if children is None or smoker is None:
            st.warning("Please select both number of children and smoking status.")
        else:
            sex_enc = 0 if gender == "male" else 1
            smoker_enc = 0 if smoker == "no" else 1

            features = [[int(age), sex_enc, float(bmi), int(children), smoker_enc]]
            prediction = round(float(model.predict(features)[0]), 2)

            st.success(f"Estimated Health Insurance Premium: ${prediction:,.2f}")
import os

import requests
import streamlit as st

from scoring import score_application


def get_score(data):
    api_url = os.environ.get("API_URL", "").strip().rstrip("/")
    if not api_url:
        return score_application(data)

    endpoint = api_url if api_url.endswith("/score") else f"{api_url}/score"
    response = requests.post(endpoint, json=data, timeout=10)
    response.raise_for_status()
    return response.json()


st.set_page_config(page_title="Loan Risk Demo")
st.title("Loan Risk Demo")
st.caption("Course project using synthetic data. For demonstration only.")

with st.form("loan_application"):
    data = {
        "monthly_income_inr": st.number_input("Monthly income (₹)", 15_000, 150_000, 120_000, step=1_000),
        "loan_amount_inr": st.number_input("Loan amount (₹)", 50_000, 500_000, 200_000, step=1_000),
        "tenure_months": st.selectbox("Tenure (months)", [12, 24, 36, 48, 60], index=2),
        "credit_score": st.number_input("Credit score", 300, 900, 780),
        "existing_emi_inr": st.number_input("Existing monthly EMI (₹)", 0, 30_000, 5_000, step=500),
    }
    submitted = st.form_submit_button("Score application", type="primary")

if submitted:
    try:
        result = get_score(data)
    except requests.RequestException as error:
        st.error(f"The scoring API could not complete the request: {error}")
    else:
        display = {"Approve": st.success, "Review": st.warning, "Reject": st.error}
        display[result["decision"]](result["decision"])
        st.metric("Estimated default probability", f"{result['default_probability']:.3f}")

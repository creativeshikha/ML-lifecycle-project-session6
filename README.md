# Sabarmati Finance Loan Risk Demo

A course project that trains a Random Forest on 4,000 synthetic loan applications for a fictional NBFC. The scoring function shares one saved model between the FastAPI and Streamlit apps.

## Live demo

Deployment pending. Add the verified Streamlit Community Cloud URL here once the public GitHub repository is deployed.

## Training and local testing

1. Open `loan_risk_training.ipynb` in JupyterLab and run all cells to reproduce the classification report and regenerate `loan_model.joblib`. The trained model is also included.
2. In the project folder, install the Streamlit dependencies with `python -m pip install -r requirements.txt`. For local API testing, also run `python -m pip install fastapi uvicorn`.
3. Run `python -m uvicorn api:app --port 8000` in Terminal. Import `loan_risk_app.postman_collection.json` into Postman and run both requests. Save a screenshot showing the expected results as `api_postman_test.png`.
4. In a second Terminal, from the same project folder and Python environment, run `API_URL=http://127.0.0.1:8000 python -m streamlit run app.py`. Score the three examples below. Stop the Streamlit process with Control+C, then run `env -u API_URL python -m streamlit run app.py` and confirm the same results.

## Deployment

Push the project files to the public `loan_risk_app` GitHub repository. In Streamlit Community Cloud, select the free deployment for that repository and set the entry point to `app.py`. Leave `API_URL` unset so the deployed app uses the bundled model. Once the app is live, retest the three examples and add the verified URL above.

## Verified local predictions

| Monthly income (₹) | Loan amount (₹) | Tenure (months) | Credit score | Existing EMI (₹) | Default probability | Decision |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 120,000 | 200,000 | 36 | 780 | 5,000 | 0.053 | Approve |
| 55,000 | 300,000 | 24 | 620 | 13,000 | 0.445 | Review |
| 22,000 | 400,000 | 12 | 450 | 9,000 | 0.932 | Reject |

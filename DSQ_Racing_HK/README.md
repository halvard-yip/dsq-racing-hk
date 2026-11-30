# DSQ Racing HK

Hong Kong horse racing historical data analytics, built with Streamlit.

## Run locally
```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository named `dsq-racing-hk`.
2. Upload all contents of this folder, including the hidden `.streamlit` directory.
3. In Streamlit Community Cloud, choose the repository and set the main file to `app.py`.
4. Deploy and choose an available app URL.

## Data
2025/26 historical jockey records and trainer season summaries.
The jockey archive covers five jockeys; trainer summaries cover all runners for five trainers.
Historical analysis only; no forecasts.

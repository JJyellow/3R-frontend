# 3R Frontend - RGB Pixel CSV Viewer

Streamlit web interface for uploading RGB pixel CSV files, validating dimensions via the FastAPI backend, and rendering the reconstructed image and pixel table.

## Run Locally
```bash
pip install -r requirements.txt
BACKEND_URL=[http://127.0.0.1:8080](http://127.0.0.1:8080) streamlit run app.py
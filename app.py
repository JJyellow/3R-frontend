"""Streamlit frontend for RGB pixel CSV visualization."""

import os

import numpy as np
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8080")

st.set_page_config(page_title="Pixel CSV Viewer", layout="centered")
st.title("RGB Pixel CSV Viewer")
st.write(
    "Upload a CSV file containing `r`, `g`, and `b` columns (values 0–255) along with "
    "the image width and height. The backend validates the data, computes RGB channel "
    "means, and renders the reconstructed pixel image and table."
)

uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
col1, col2 = st.columns(2)
with col1:
    width = st.number_input("Width (px)", min_value=1, value=16, step=1)
with col2:
    height = st.number_input("Height (px)", min_value=1, value=16, step=1)

if st.button("Render Image", type="primary"):
    if uploaded_file is None:
        st.warning("Please upload a CSV file first.")
    else:
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")}
        data = {"width": int(width), "height": int(height)}
        try:
            res = requests.post(
                f"{BACKEND_URL}/predict", files=files, data=data, timeout=10
            )
            if res.status_code == 200:
                payload = res.json()
                means = payload["channel_means"]

                m1, m2, m3 = st.columns(3)
                m1.metric("R Mean", f"{means['r']:.2f}")
                m2.metric("G Mean", f"{means['g']:.2f}")
                m3.metric("B Mean", f"{means['b']:.2f}")

                pixels = payload["pixels"]
                img = np.array(
                    [[p["r"], p["g"], p["b"]] for p in pixels], dtype=np.uint8
                ).reshape((payload["height"], payload["width"], 3))

                st.subheader("Reconstructed Image")
                st.image(
                    img,
                    caption=f"{payload['width']}x{payload['height']} Image",
                    width=320,
                )

                st.subheader("Validated Pixel Table")
                st.dataframe(pixels, use_container_width=True)
            else:
                detail = res.json().get("detail", "Unknown validation error")
                st.error(f"Validation failed ({res.status_code}): {detail}")
        except requests.RequestException as exc:
            st.error(f"Could not connect to backend API at {BACKEND_URL}: {exc}")
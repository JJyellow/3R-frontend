# 3R Frontend — RGB Pixel CSV Viewer & Demo Runbook

A Streamlit frontend for the 3R course that uploads an RGB pixel CSV file along with image dimensions (`width` and `height`) to the FastAPI backend (`JJyellow/3R--`), rendering the reconstructed pixel image, channel statistics, and validation feedback.

## Repositories & Docker Hub Releases

* **Frontend Repo**: https://github.com/jjyellow/3R-frontend (Tag: `v1.0.0`)
* **Backend Repo**: https://github.com/JJyellow/3R-- (Tag: `v0.2.0`)
* **Frontend Docker Hub**: https://hub.docker.com/r/jjyellow/3r-frontend (`jjyellow/3r-frontend:1.0.0`)
* **Backend Docker Hub**: https://hub.docker.com/r/jjyellow/practice1 (`jjyellow/practice1:0.2.0`)

## Code Layout

| File | Job |
|---|---|
| `app.py` | Streamlit UI: handles CSV upload, dimension inputs, HTTP requests to backend, error handling, and image/table rendering |
| `requirements.txt` | Python dependencies (`streamlit`, `requests`, `numpy`, `pandas`) |
| `Dockerfile` | Containerizes the Streamlit app on port `8501` |
| `.github/workflows/docker-publish.yml` | CI/CD workflow that builds and pushes the frontend image to Docker Hub on `main` or `v*` tags |

---

## Live Demo Runbook (7-Step Checklist)

### Step 1: Dataset, Question & Expected Behavior
* **Dataset**: `data/heart_16x16.csv` (256 rows of synthetic public RGB pixel values, columns `r`, `g`, `b` in `[0, 255]`).
* **Question**: Does the exported flat pixel CSV contain valid 8-bit RGB channels and match the expected `(width, height)` geometry without channel shifts or out-of-range corruption?
* **Expected Behavior**: The backend validates row count (`width * height`) and RGB range (`0–255`), computes per-channel means (`R: 239.41`, `G: 154.80`, `B: 168.16`), and the frontend reconstructs the 16×16 heart pixel image and data table.

### Step 2: Pull Release Image & Run CLI via Docker
```bash
cd ~/3R--
docker pull jjyellow/practice1:0.2.0
docker run --rm -v "$(pwd)/data:/data" jjyellow/practice1:0.2.0 practice1 /data/heart_16x16.csv --width 16 --height 16
<p align="center">
  <img src="static/logo.svg" width="90" alt="EasyOCR Application logo">
</p>
 
<h1 align="center">EasyOCR Application</h1>
 
<p align="center">Extract text from images and PDF documents in your browser.</p>
 
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" alt="Python 3.12">
  <img src="https://img.shields.io/badge/OCR-EasyOCR-green" alt="EasyOCR">
  <img src="https://img.shields.io/badge/Backend-Flask-black?logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/Vision-OpenCV-red?logo=opencv" alt="OpenCV">
</p>
 
## 📌 Overview
 
A web application that combines the EasyOCR deep learning library with a Flask backend. Upload a file, choose a language, and get the recognised text with a confidence score for each detection.
 
## ⚙️ Features
 
- JPG, JPEG, PNG and PDF input
- English, Hindi, Japanese, Korean and Simplified Chinese
- Bounding boxes around detected text
- Summary: word count, confidence range and processing time
- Copy text, or download as TXT or Excel
- Loading indicator during extraction
 
## 🏗️ How It Works
 
```mermaid
flowchart LR
    A[Browser] -->|Upload| B[Flask: app.py]
    B --> C[ocr_engine.py]
    C --> D[EasyOCR]
    D --> E[Text, scores and boxes]
    E --> A
```
 
## 🖥️ Screenshots
 
<p align="center">
  <img src="screenshots/1.jpg" width="48%" alt="Screenshot 1">
  <img src="screenshots/2.jpg" width="48%" alt="Screenshot 2">
</p>
<p align="center">
  <img src="screenshots/3.jpg" width="48%" alt="Screenshot 3">
  <img src="screenshots/4.jpg" width="48%" alt="Screenshot 4">
</p>
 
## 🛠️ Tech Stack
 
| Layer | Tools |
|---|---|
| Backend | Python, Flask |
| OCR | EasyOCR, PyTorch |
| Processing | OpenCV, NumPy, PyMuPDF |
| Export | Pandas |
| Frontend | HTML, CSS, JavaScript |
 
## 🚀 Getting Started
 
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd EasyOCR_Project
python -m venv venv
venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
```
 
Install **one** of these:
 
```bash
pip install -r requirements-cpu.txt   # CPU
pip install -r requirements-gpu.txt   # NVIDIA GPU
```
 
Run the app:
 
```bash
python app.py
```
 
Open http://127.0.0.1:5000 if it does not open by itself. The first run for a language may take a few minutes while its model downloads.
 
## 📂 Project Structure
 
```
EasyOCR_Project/
├── app.py
├── ocr_engine.py
├── templates/index.html
├── static/              # style.css, script.js, loader.js, logo.svg
├── screenshots/
├── requirements-cpu.txt
├── requirements-gpu.txt
├── .gitignore
└── README.md
```
 
## ⚠️ Limitations
 
- Accuracy depends on image quality; blur, handwriting and complex layouts reduce it.
- Processing time depends on file size and hardware.
- Verify results before any official or critical use.
 
## 👤 Author

**Vishal Katiyar**  
MBA (Business Analytics), University of Hyderabad  
*B.Pharm — Combining healthcare domain knowledge with applied analytics & AI*

**Vishal Katiyar**  
MBA (Business Analytics), University of Hyderabad  

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/vishalkatiyar500)
 
*Developed for educational and portfolio purposes.*
 
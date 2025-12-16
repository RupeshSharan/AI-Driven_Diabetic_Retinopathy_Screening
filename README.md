# 🩺 AI-Driven Diabetic Retinopathy Screening

A deep learning–based web application for **automated diabetic retinopathy (DR) screening** from retinal fundus images. The system is designed for **binary clinical screening** (Disease vs No Disease) while internally leveraging a **5-class DR severity model**.

---

## 🚀 Features

* Binary DR screening (Consult Doctor / No DR Detected)
* Uses a pretrained CNN model (`.keras` format)
* Image input via browser (Streamlit UI)
* Top-2 confidence reporting
* Confidence interpretation (High / Medium / Low)
* CPU-only inference (no GPU required)
* Clean, mobile-responsive UI

---

## 🧠 Model Details

* Input size: **224 × 224 × 3**
* Architecture: EfficientNet-based CNN
* Training classes:

  * No DR
  * Mild
  * Moderate
  * Severe
  * Proliferative DR
* Validation accuracy: **~76%**

> 🔍 For deployment, outputs are mapped to **binary screening**:

* **No DR** → Healthy
* **Any other class** → Disease detected (Consult Doctor)

---

## 🖥️ Demo UI

* Upload retinal fundus image
* Get screening decision
* View confidence level & top predictions



## ⚙️ Installation & Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Screening Logic

| Prediction           | Action                     |
| -------------------- | -------------------------- |
| No DR                | No immediate concern       |
| Mild – Proliferative | Consult an ophthalmologist |

---

## ⚠️ Disclaimer

This application is intended **only for educational and screening purposes**. It is **not a medical diagnostic tool**.

---

## 👨‍💻 Author

**Rupesh Sharan**
Aspiring Data Scientist / ML Engineer

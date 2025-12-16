# AI-Driven Diabetic Retinopathy Screening

## Abstract

Diabetic Retinopathy (DR) is a leading cause of preventable blindness among diabetic patients. Early screening is critical but often limited by access to trained specialists. This project presents a deep learning–based system for **automated DR screening** using retinal fundus images. The proposed system performs **binary screening (Disease vs No Disease)** while being trained on a **five-class DR severity dataset**. A lightweight web interface enables practical deployment without GPU requirements.

---

## 1. Introduction

Diabetic Retinopathy is a microvascular complication of diabetes that can progress silently. Manual screening is time-consuming and resource-intensive. Automated screening systems can assist clinicians by prioritizing patients requiring urgent attention.

This project aims to:

* Build a CNN-based DR screening model
* Deploy it as an easy-to-use web application
* Emphasize clinical screening rather than fine-grained diagnosis

---

## 2. Dataset

* Retinal fundus images
* Five severity classes:

  * No DR
  * Mild
  * Moderate
  * Severe
  * Proliferative DR
* Images resized to **224 × 224**
* Train/validation split applied

---

## 3. Methodology

### 3.1 Model Architecture

* EfficientNet-based convolutional neural network
* Transfer learning with fine-tuning
* Softmax output for 5-class classification

### 3.2 Binary Screening Strategy

For real-world usability, predictions are mapped as:

* **No DR** → Healthy
* **Mild to Proliferative DR** → Disease Detected

This approach aligns with clinical screening goals.

### 3.3 Evaluation Metrics

* Validation Accuracy: ~76%
* Confusion matrix analyzed during training
* Emphasis on sensitivity over specificity

---

## 4. Deployment

* Model saved in `.keras` format
* Streamlit-based frontend
* CPU-only inference
* Browser-based UI for accessibility

---

## 5. Results

* Successful real-time inference
* Clear screening decisions
* Confidence interpretation improves trust

---

## 6. Limitations

* Model trained on limited dataset
* Not a substitute for clinical diagnosis
* Performance varies with image quality

---

## 7. Future Work

* Larger and more diverse datasets
* Clinical validation
* Integration with hospital systems
* Explainability modules (Grad-CAM)

---

## 8. Conclusion

The proposed system demonstrates that deep learning can effectively assist in diabetic retinopathy screening. By focusing on binary screening decisions and ease of deployment, the project bridges the gap between research and real-world usability.

---

## References

1. Gulshan et al., *Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy*, JAMA.
2. TensorFlow & Keras Documentation
3. EfficientNet: Rethinking Model Scaling

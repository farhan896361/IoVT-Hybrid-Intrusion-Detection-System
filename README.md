# IoVT-Hybrid-Intrusion-Detection-System
# A Robust Hybrid Model for Intrusion Detection System in the Internet of Vehicular Things (IoVT)

## 📌 Project Overview
This project implements a **Hybrid Intrusion Detection System (IDS)** designed to secure connected vehicular networks (**Internet of Vehicular Things - IoVT**) against cyber threats such as Denial of Service (DoS), Spoofing, and Packet Injection attacks. 

Developed as part of my **MSc Cyber Security dissertation at Edinburgh Napier University**, the model combines **signature-based filtering** with **machine learning anomaly detection** to identify malicious network traffic while minimizing false positives—a critical requirement for modern **Security Operations Centres (SOC)**.
---

## 🛠️ Tech Stack & Libraries
* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy
* **Machine Learning:** Scikit-learn (Random Forest, Decision Tree, Isolation Forest)
* **Environment:** Jupyter Notebook
---

## ⚙️ Methodology
1. **Data Preprocessing:** Cleaned raw vehicular network traffic logs, handled missing values, encoded categorical features, and normalized numerical attributes using `StandardScaler`.
2. **Feature Engineering:** Selected high-impact network flow features (packet rate, inter-arrival time, payload size, protocol flags) to improve detection speed and accuracy.
3. **Hybrid Detection Engine:**
   * **Stage 1 (Signature Layer):** Filters known attack signatures rapidly with low latency.
   * **Stage 2 (ML Anomaly Layer):** Classifies unknown/zero-day anomalies using trained Scikit-learn classifiers.
4. **Evaluation:** Assessed model performance using **Accuracy, Precision, Recall, F1-Score, and False Positive Rate (FPR)**.
---

## 🛡️ Relevance to SOC Operations
* **Alert Fatigue Reduction:** Tuning classification thresholds to reduce false positives mirrors Tier-1/Tier-2 SIEM rule optimization.
* **Network Telemetry Analysis:** Identifying abnormal packet behaviour in IoVT traffic directly translates to network intrusion triage using tools like Splunk, Zeek, and Wireshark.
---

## 🚀 How to Run
```bash
git clone [https://github.com/YOUR-USERNAME/IoVT-Hybrid-Intrusion-Detection-System.git](https://github.com/YOUR-USERNAME/IoVT-Hybrid-Intrusion-Detection-System.git)
cd IoVT-Hybrid-Intrusion-Detection-System
pip install pandas scikit-learn numpy jupyter
jupyter notebook iovt_hybrid_ids.ipynb

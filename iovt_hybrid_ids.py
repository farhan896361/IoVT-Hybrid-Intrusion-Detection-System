```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# 1. Generate Simulated IoVT Network Traffic Dataset
np.random.seed(42)
n_samples = 2000

data = {
    'packet_rate': np.concatenate([np.random.normal(50, 10, 1500), np.random.normal(300, 50, 500)]),
    'payload_size': np.concatenate([np.random.normal(64, 15, 1500), np.random.normal(512, 100, 500)]),
    'inter_arrival_time': np.concatenate([np.random.normal(0.02, 0.005, 1500), np.random.normal(0.001, 0.0005, 500)]),
    'known_signature_flag': np.concatenate([np.zeros(1500), np.random.choice([0, 1], size=500, p=[0.4, 0.6])]),
    'label': np.concatenate([np.zeros(1500), np.ones(500)])  # 0 = Normal, 1 = Attack (DoS/Injection)
}

df = pd.DataFrame(data)

# 2. Stage 1: Signature-Based Detection Layer
signature_detected = df[df['known_signature_flag'] == 1]
remaining_traffic = df[df['known_signature_flag'] == 0].copy()

print(f"[Stage 1 - Signature Layer] Detected {len(signature_detected)} known malicious flows immediately.")

# 3. Stage 2: Machine Learning Anomaly Detection Layer
X = remaining_traffic[['packet_rate', 'payload_size', 'inter_arrival_time']]
y = remaining_traffic['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

# 4. Evaluation Metrics
print("\n[Stage 2 - ML Anomaly Layer Evaluation]")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Normal Traffic', 'Anomalous Attack']))

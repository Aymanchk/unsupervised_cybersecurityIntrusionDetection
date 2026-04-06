import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder, StandardScaler
import matplotlib.pyplot as plt
import pickle

df = pd.read_csv("cybersecurity_intrusion_data.csv")

df = df.drop(columns=["session_id", "attack_detected"])
df["encryption_used"] = df["encryption_used"].fillna("None")

le = LabelEncoder()
for col in df.select_dtypes(include="object").columns:
    df[col] = le.fit_transform(df[col])

scaler = StandardScaler()
X = scaler.fit_transform(df)

model = KMeans(n_clusters=2, random_state=42, n_init=10)
model.fit(X)

labels = model.labels_
print(f"Cluster 0: {(labels == 0).sum()} sessions")
print(f"Cluster 1: {(labels == 1).sum()} sessions")

with open("kmeans_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print("Model saved!")

plt.figure(figsize=(10, 6))
plt.scatter(X[:, 0], X[:, 3], c=labels, cmap="coolwarm", alpha=0.5)
plt.xlabel("network_packet_size (scaled)")
plt.ylabel("session_duration (scaled)")
plt.title("K-Means Clustering (k=2)", fontsize=14, fontweight="bold", color="navy")
plt.colorbar(label="Cluster")
plt.tight_layout()
plt.savefig("clusters.png")
plt.show()
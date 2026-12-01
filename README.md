# Network Session Clustering with K-Means

![Clustering Result](clusters.png)

## Project Description
This learning project uses **K-Means**, an unsupervised learning algorithm, to group 9,537 network sessions into two clusters.

**It does not detect attacks.** When the clusters were compared with the attack labels, they did not separate attacks from normal sessions (see [Results and Limitations](#results-and-limitations)).

The model is trained on a dataset using the following features:
- `network_packet_size`
- `protocol_type` (TCP, UDP, ICMP)
- `session_duration`
- `ip_reputation_score`
- `failed_logins`
And four other attributes. The `attack_detected` label is not used for training.

## Results and Limitations

The labels were used only after clustering, to check the result (`random_state=42`, `n_init=10`):

| Cluster | Normal sessions | Attacks |
|---|---|---|
| 0 | 54.3% | 45.7% |
| 1 | 55.5% | 44.5% |

- Attacks make up 44.7% of the whole dataset, so both clusters are close to the overall share.
- The adjusted Rand index is 0.0009. A value near 0 means the clusters match the labels no better than random grouping.
- The silhouette score is about 0.20 (on a sample of 5,000 sessions), so the clusters are weakly separated.
- The web page labels cluster 0 as "Suspicious Activity" and the other cluster as "Normal Activity". These results do not support those labels, so **do not use them for security decisions**.
- This check was run separately and is not part of `train_model.py`.

---

## Project Structure
- `train_model.py` — Script for data preprocessing, model training, and exporting artifacts (`kmeans_model.pkl`, `scaler.pkl`). It also generates a clustering distribution plot.
- `test_model.py` — A console script for manual testing. Allows interactive entry of session parameters and returns clustering results immediately.
- `app.py` — A Flask web application providing a graphical user interface (GUI) and REST API for model integration.
- `templates/` — HTML templates for the web application interface.

---

## Instructions

### 1. Environment Setup
It is recommended to use a virtual environment:
```bash
python3 -m venv venv

# Activation on macOS/Linux:
source venv/bin/activate
# Activation on Windows:
# venv\Scripts\activate
```

### 2. Install Dependencies
Install all required libraries with a single command:
```bash
pip install -r requirements.txt
```

### 3. Model Training (Optional)
If you wish to retrain the model on new data (`cybersecurity_intrusion_data.csv`), run:
```bash
python3 train_model.py
```
> *After execution, the plots will be saved to `clusters.png`, and the model and scaler to `.pkl` files.*

### 4. Running the Application

**Option A: Web Interface (Flask)**
```bash
python3 app.py
```
Open your browser at: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

**Option B: Console Mode**
```bash
python3 test_model.py
```
*Follow the on-screen instructions to enter data and receive the clustering result.*

---

## Technology Stack
- **Python 3**
- **Scikit-Learn** — Machine learning and data preprocessing
- **Pandas & NumPy** — Data manipulation and analysis
- **Matplotlib** — Data visualization
- **Flask** — Lightweight web framework for API and UI

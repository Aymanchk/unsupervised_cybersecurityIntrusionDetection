# Cybersecurity Intrusion Detection System

![Clustering Result](clusters.png)

## Project Description
This project is an intrusion detection system based on *unsupervised learning*, specifically **K-Means Clustering**. 
The application analyzes network activity parameters and groups sessions into clusters, helping to identify suspicious or anomalous patterns characteristic of cyberattacks.

The model is trained on a dataset using the following features:
- `network_packet_size`
- `protocol_type` (TCP, UDP, ICMP)
- `session_duration`
- `ip_reputation_score`
- `failed_logins`
And various other attributes.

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

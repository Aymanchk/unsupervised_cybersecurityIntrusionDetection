import pickle
import numpy as np

with open("kmeans_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

while True:
    try:
        pkt  = input("network_packet_size (int):      ")
        if pkt.lower() == "q": break
        pkt  = int(pkt)
        prot = int(input("protocol_type (0=ICMP,1=TCP,2=UDP): "))
        log  = int(input("login_attempts (int):          "))
        dur  = float(input("session_duration (float):      "))
        enc  = int(input("encryption_used (0=AES,1=DES,2=None): "))
        ip_s = float(input("ip_reputation_score (0.0-1.0): "))
        fail = int(input("failed_logins (int):           "))
        brow = int(input("browser_type (0=Chrome,1=Edge,2=Firefox,3=Safari,4=Unknown): "))
        unus = int(input("unusual_time_access (0 or 1):  "))

        X_new = np.array([[pkt, prot, log, dur, enc, ip_s, fail, brow, unus]])
        X_scaled = scaler.transform(X_new)
        cluster = model.predict(X_scaled)[0]

        print(f"\n Cluster: {cluster}\n")

    except KeyboardInterrupt:
        break

import pandas as pd, os
os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/flows.csv")
df.groupby("dst_port")["bytes"].sum().sort_values(ascending=False).head(10).to_csv("outputs/top_ports.csv")
df[df["dst_port"].isin([23,2323,3389,5900,6379,27017])].to_csv("outputs/suspicious_flows.csv", index=False)
print("✅ Rapports -> outputs/top_ports.csv & outputs/suspicious_flows.csv")
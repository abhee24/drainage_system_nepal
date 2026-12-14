
import pandas as pd
import matplotlib.pyplot as plt

# DRAINAGE SYSTEM NEPAL PROJECT

print("=" * 50)
print("       DRAINAGE SYSTEM NEPAL")
print("=" * 50)

# Drainage data
data = {
    "Location": ["Kathmandu", "Lalitpur", "Bhaktapur",
                 "Pokhara", "Chitwan", "Biratnagar"],
    "Rainfall": [80, 65, 90, 75, 110, 95],
    "Water_Level": [75, 55, 85, 60, 95, 80],
    "Blockage": [40, 20, 70, 30, 85, 60]
}

df = pd.DataFrame(data)

# Flood risk calculation
def flood_risk(rain, water, blockage):
    score = rain*0.3 + water*0.4 + blockage*0.3

    if score >= 75:
        return "HIGH RISK"
    elif score >= 50:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"

df["Flood_Risk"] = df.apply(
    lambda x: flood_risk(
        x["Rainfall"], x["Water_Level"], x["Blockage"]
    ), axis=1
)

# Display drainage report
print("\nDRAINAGE MONITORING REPORT\n")
print(df.to_string(index=False))

# Warning system
print("\nFLOOD ALERT SYSTEM")

for _, row in df.iterrows():
    print("\nLocation:", row["Location"])

    if row["Flood_Risk"] == "HIGH RISK":
        print("WARNING! Immediate action required!")
    elif row["Flood_Risk"] == "MEDIUM RISK":
        print("ALERT! Monitor drainage system.")
    else:
        print("SAFE! Normal drainage condition.")

# Rainfall graph
plt.figure(figsize=(10, 5))
plt.bar(df["Location"], df["Rainfall"])
plt.title("Rainfall Monitoring in Nepal")
plt.xlabel("Location")
plt.ylabel("Rainfall (mm)")
plt.grid(axis="y")
plt.show()

# Flood risk graph
risk = df["Flood_Risk"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(risk, labels=risk.index, autopct="%1.1f%%")
plt.title("Flood Risk Analysis - Nepal")
plt.show()

# Save report
df.to_csv("Nepal_Drainage_Report.csv", index=False)

print("\nReport saved successfully!")
print("DRAINAGE SYSTEM COMPLETED")
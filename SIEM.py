

from math import e
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt  
from google import genai
import json






# Load CSV into DataFrame
df_logs = pd.read_csv("logs1.csv")

# convert timestamp column to datetime type
df_logs['timestamp'] = pd.to_datetime(df_logs['timestamp'])

df_logs = pd.DataFrame(df_logs)

print (df_logs)

#convert timestamp to datetime

df_logs["timestamp"] = pd.to_datetime(df_logs["timestamp"])

#create a minute-level time bucket
df_logs["minute"] = df_logs["timestamp"].dt.floor("min")

print("\nLogs with time buckets:")
print(df_logs)



#count login attemps per user per minute

login_counts = (
    df_logs.groupby(["minute", "user"]).size().reset_index(name="login_attempts")
)

print("\nLogin attempts per user per minute:")
print(login_counts)
# Save login_counts to CSV
login_counts.to_csv("results/login_attempts_per_user_per_minute.csv", index=False)

print("CSV file saved successfully.")



# ML input(should be 2D)
X = login_counts["login_attempts"].values.reshape(-1, 1)

print("\nML input:")
print(X)


#initialize the anomaly detection model

model = IsolationForest(contamination=0.2, random_state=42)

# Train the model
model.fit(X)


# Predict anomalies
labels = model.predict(X)
# +1 = normal, -1 = anomaly

login_counts["anomaly"] = labels

print("\nAnomaly detection results:")
print(login_counts)


# Filter anomalous events
anomalies = login_counts[login_counts["anomaly"] == -1]

print("\nDetected Anomalies:")
print(anomalies)

anomalies.to_csv("results/detected_anomalies.csv", index=False)

print("Detected anomalies saved to CSV successfully.")


# Get anomaly scores (lower = more abnormal)

scores = model.decision_function(X)

login_counts["anomaly_score"] = scores

print("\nAnomaly scores:")
print(login_counts)



def severity(score):
    if score < -0.1:
        return "HIGH"
    elif score < 0:
        return "MEDIUM"
    else:
        return "LOW"

login_counts["severity"] = login_counts["anomaly_score"].apply(severity)

print("\nAnomalies with severity:")
print(login_counts)

# Save login_counts with severity to CSV
login_counts.to_csv("results/login_counts_with_severity.csv", index=False)

print("Login counts with severity saved to CSV successfully.")


# visualize behavior

plt.figure()
plt.plot(login_counts["login_attempts"], marker="o", label="Login Attempts")
plt.scatter(
    login_counts.index[login_counts["anomaly"] == -1],
    login_counts["login_attempts"][login_counts["anomaly"] == -1],
    label = "Anomalies"
)
plt.xlabel("Event index")
plt.ylabel("Login attempts per minute")
plt.title("SIEM Login Anomaly Detection")
plt.legend()
plt.savefig("results/login_anomalies.png", dpi=300)
plt.show()

# AI 
anomalies = login_counts[login_counts["anomaly"] == -1]

alerts =[]
for _, row in anomalies.iterrows():
    alert_text = f"Time: {row['minute']}, User: {row['user']}, Login attempts:{row['login_attempts']}, Severity: {row["severity"]}"
    alerts.append(alert_text)

print()
for alert in alerts:
    print(alert)




#integration of LLM

with open("api_key.txt", "r") as f:
    api_key = f.read().strip() 

client = genai.Client(api_key = api_key)

ai_reports = []

for alert in alerts:
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents=f"You are a SOC analyst. Analyze this anomaly and provide a JSON response with the following structure: {{\"alert\": \"<original alert>\", \"analysis\": \"<your analysis>\", \"recommendation\": \"<recommended action>\"}}. Anomaly details: {alert}"
    )
    
    # Try to extract JSON from the response
    response_text = response.text.strip()
    
    # Remove markdown code blocks if present
    if response_text.startswith("```json"):
        response_text = response_text[7:]
    elif response_text.startswith("```"):
        response_text = response_text[3:]
    if response_text.endswith("```"):
        response_text = response_text[:-3]
    response_text = response_text.strip()
    
    try:
        # Parse JSON response
        report_json = json.loads(response_text)
        ai_reports.append(report_json)
        print(json.dumps(report_json, indent=2))
    except json.JSONDecodeError:
        # If parsing fails, create a structured JSON with the raw response
        report_json = {
            "alert": alert,
            "analysis": response_text,
            "recommendation": "Review manually"
        }
        ai_reports.append(report_json)
        print(json.dumps(report_json, indent=2))

# Save all reports to a JSON file
with open("results/ai_reports.json", "w") as f:
    json.dump(ai_reports, f, indent=2, default=str)

print(f"\nAll AI reports saved to ai_reports.json")
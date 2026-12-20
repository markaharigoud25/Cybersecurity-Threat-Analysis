"""Cybersecurity threat analysis using reproducible synthetic incident records."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
attacks = ["Phishing", "Malware", "Ransomware", "DDoS", "SQL Injection", "Brute Force", "Insider Threat"]
industries = ["Banking", "Healthcare", "Education", "Government", "E-commerce", "IT Services"]
severity = ["Low", "Medium", "High", "Critical"]
loss_range = dict(zip(attacks, [(5,40),(10,60),(50,200),(10,70),(15,80),(5,30),(20,100)]))

def generate_data():
    np.random.seed(42)
    n = 500
    data = pd.DataFrame({
        "Month": np.random.choice(months, n, p=[.06,.06,.07,.07,.08,.08,.09,.09,.09,.10,.10,.11]),
        "Attack_Type": np.random.choice(attacks, n, p=[.28,.20,.12,.14,.10,.10,.06]),
        "Industry": np.random.choice(industries, n, p=[.25,.20,.15,.15,.15,.10]),
        "Severity": np.random.choice(severity, n, p=[.30,.35,.25,.10])
    })
    data["Loss_Lakhs"] = [np.random.randint(*loss_range[a]) for a in data["Attack_Type"]]
    return data

def main():
    data = generate_data()
    data.to_csv("incidents.csv", index=False)
    print(data.head(10))
    print(data["Loss_Lakhs"].describe().round(2))
    print("Most common attack:", data["Attack_Type"].value_counts().idxmax())
    print("Most targeted industry:", data["Industry"].value_counts().idxmax())
    print("Total loss (INR lakhs):", data["Loss_Lakhs"].sum())
    print("Costliest attack:", data.groupby("Attack_Type")["Loss_Lakhs"].mean().idxmax())
    fig, ax = plt.subplots(2, 3, figsize=(17, 10))
    data["Attack_Type"].value_counts().plot.bar(ax=ax[0,0],color="#3577af",title="Incidents by attack")
    data["Severity"].value_counts().plot.pie(ax=ax[0,1],autopct="%1.1f%%",title="Severity share",ylabel="")
    data["Month"].value_counts().reindex(months).plot.line(ax=ax[0,2],marker="o",title="Monthly incidents")
    data["Industry"].value_counts().plot.barh(ax=ax[1,0],color="#45988b",title="Incidents by industry")
    sns.heatmap(pd.crosstab(data["Attack_Type"],data["Industry"]),annot=True,fmt="d",cmap="Blues",ax=ax[1,1])
    ax[1,1].set_title("Attack / industry heatmap")
    data.groupby("Attack_Type")["Loss_Lakhs"].mean().sort_values().plot.bar(ax=ax[1,2],color="#e3a551",title="Average loss (INR lakhs)")
    for a in [ax[0,0],ax[1,2]]: a.tick_params(axis="x",rotation=45)
    fig.suptitle("Cybersecurity Threat Analysis — Synthetic dataset")
    fig.tight_layout()
    fig.savefig("threat_analysis.png",dpi=150)
    plt.show()

if __name__ == "__main__":
    main()

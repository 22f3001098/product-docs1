# chart.py

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# -----------------------------
# Generate synthetic data
# -----------------------------
np.random.seed(42)  # reproducibility

channels = ['Email', 'Phone', 'Chat', 'Social Media']
data = []

for channel in channels:
    if channel == 'Email':
        response_times = np.random.normal(loc=24, scale=6, size=100)  # hours
    elif channel == 'Phone':
        response_times = np.random.normal(loc=5, scale=2, size=100)   # minutes
    elif channel == 'Chat':
        response_times = np.random.normal(loc=2, scale=1, size=100)   # minutes
    else:  # Social Media
        response_times = np.random.normal(loc=12, scale=4, size=100)  # hours

    for rt in response_times:
        data.append({'Channel': channel, 'ResponseTime': max(rt, 0)})

df = pd.DataFrame(data)

# -----------------------------
# Set Seaborn styling
# -----------------------------
sns.set_style("whitegrid")
sns.set_context("talk")  # presentation-ready

# -----------------------------
# Create violinplot
# -----------------------------
plt.figure(figsize=(8, 8))  # 512x512 px equivalent at 64 dpi
sns.violinplot(x='Channel', y='ResponseTime', data=df, palette='Set2', inner='quartile')

plt.title('Customer Support Response Time Distribution by Channel', fontsize=16)
plt.xlabel('Support Channel', fontsize=14)
plt.ylabel('Response Time (Hours / Minutes)', fontsize=14)

plt.tight_layout()
plt.savefig('chart.png', dpi=64, bbox_inches='tight')
plt.show()

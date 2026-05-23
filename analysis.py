import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder if not exists
os.makedirs('charts', exist_ok=True)

# =====================
# STEP 1 - Load Data
# =====================
df = pd.read_csv('marketing_funnel_dataset.csv')
print("✅ Dataset Loaded!")
print(df.head())

# =====================
# STEP 2 - Funnel Analysis
# =====================
stages = ['Awareness', 'Interest', 'Consideration', 'Intent', 'Purchase']
totals = df[stages].sum()

print("\n📊 FUNNEL STAGE TOTALS")
print("="*40)
for stage in stages:
    print(f"{stage}: {totals[stage]}")

# =====================
# STEP 3 - Drop-off %
# =====================
print("\n📉 DROP-OFF ANALYSIS")
print("="*40)
for i in range(len(stages)-1):
    dropoff = ((totals[stages[i]] - totals[stages[i+1]]) / totals[stages[i]]) * 100
    print(f"{stages[i]} → {stages[i+1]}: {dropoff:.1f}% drop-off")

overall = (totals['Purchase'] / totals['Awareness']) * 100
print(f"\n✅ Overall Conversion Rate: {overall:.1f}%")

# =====================
# STEP 4 - Funnel Chart
# =====================
plt.figure(figsize=(10, 6))
colors = ['#4e79a7','#f28e2b','#e15759','#76b7b2','#59a14f']
bars = plt.barh(stages[::-1], [totals[s] for s in stages[::-1]], color=colors)

for bar, val in zip(bars, [totals[s] for s in stages[::-1]]):
    plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
             f'{int(val)}', va='center', fontsize=11)

plt.title('Marketing Funnel - Overall Performance', fontsize=15, fontweight='bold')
plt.xlabel('Number of Users')
plt.tight_layout()
plt.savefig('charts/funnel_chart.png')
plt.show()
print("✅ Funnel chart saved!")

# =====================
# STEP 5 - Channel Conversion Rate
# =====================
channel_data = df.groupby('Channel')[stages].sum()
channel_data['Conversion_Rate'] = (channel_data['Purchase'] / channel_data['Awareness'] * 100).round(2)

print("\n📊 CONVERSION RATE BY CHANNEL")
print(channel_data[['Awareness','Purchase','Conversion_Rate']])

plt.figure(figsize=(8, 5))
colors2 = ['green' if x == channel_data['Conversion_Rate'].max()
           else 'red' if x == channel_data['Conversion_Rate'].min()
           else 'steelblue' for x in channel_data['Conversion_Rate']]

plt.bar(channel_data.index, channel_data['Conversion_Rate'], color=colors2)
plt.title('Conversion Rate by Channel (%)', fontsize=14, fontweight='bold')
plt.ylabel('Conversion Rate (%)')
plt.xticks(rotation=15)

for i, v in enumerate(channel_data['Conversion_Rate']):
    plt.text(i, v + 0.2, f'{v}%', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('charts/conversion_rate.png')
plt.show()
print("✅ Conversion rate chart saved!")

# =====================
# STEP 6 - Region Analysis
# =====================
region_data = df.groupby('Region')['Purchase'].sum().reset_index()

plt.figure(figsize=(7, 5))
plt.bar(region_data['Region'], region_data['Purchase'], color='coral')
plt.title('Purchases by Region', fontsize=14, fontweight='bold')
plt.ylabel('Total Purchases')
plt.tight_layout()
plt.savefig('charts/region_chart.png')
plt.show()
print("✅ Region chart saved!")

# =====================
# STEP 7 - Recommendations
# =====================
print("""
📋 KEY RECOMMENDATIONS
=====================================
1. Biggest drop-off is Awareness → Interest
   Fix: Improve ad targeting & content

2. Email has best conversion rate
   Fix: Invest more in Email campaigns

3. Social Media has lowest conversion
   Fix: Improve landing pages

4. Intent → Purchase drop is high
   Fix: Send discount emails & reminders

5. Focus budget on Email + Organic Search
=====================================
✅ Analysis Complete!
""")
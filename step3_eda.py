import pandas as pd
import matplotlib.pyplot as plt
import os

# Create images folder if not exists
os.makedirs(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\cleaned_flights.csv")

# Set figure styling for clean professional plots
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 1.0

print("Generating Matplotlib plots...")

# ----------------------------------------------------
# Plot 1: Histogram - Distribution of Shipping Days
# ----------------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df['Shipping_Days'], bins=range(0, 9), align='left', color='#2b5c8f', edgecolor='white', rwidth=0.8)
plt.title('Distribution of Shipping Days', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Shipping Days', fontsize=11)
plt.ylabel('Number of Orders', fontsize=11)
plt.xticks(range(0, 8))
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\1_histogram_shipping_days.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Plot 2: Bar Chart - Delay Rate by Ship Mode
# ----------------------------------------------------
ship_mode_delay = df.groupby('Ship Mode')['Is_Delayed'].mean() * 100
plt.figure(figsize=(8, 5))
bars = plt.bar(ship_mode_delay.index, ship_mode_delay.values, color=['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71'], width=0.55, edgecolor='black')
plt.title('Delay Percentage (%) by Ship Mode', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Ship Mode', fontsize=11)
plt.ylabel('Delay Percentage (%)', fontsize=11)
plt.ylim(0, 100)
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f"{yval:.1f}%", ha='center', va='bottom', fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\2_barchart_delay_by_shipmode.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Plot 3: Scatter Plot - Shipping Cost vs Sales
# ----------------------------------------------------
sample_df = df.sample(n=3000, random_state=42) # sample for clean scatter plot
plt.figure(figsize=(9, 5.5))
ontime = sample_df[sample_df['Is_Delayed'] == 0]
delayed = sample_df[sample_df['Is_Delayed'] == 1]

plt.scatter(ontime['Sales'], ontime['Shipping Cost'], alpha=0.5, color='#27ae60', label='On-Time (0)', s=25)
plt.scatter(delayed['Sales'], delayed['Shipping Cost'], alpha=0.5, color='#c0392b', label='Delayed (1)', s=25)
plt.title('Shipping Cost vs Sales Amount', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Sales Amount ($)', fontsize=11)
plt.ylabel('Shipping Cost ($)', fontsize=11)
plt.legend(title='Delay Status')
plt.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\3_scatterplot_cost_vs_sales.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Plot 4: Line Chart - Monthly Order Volume & Delay Trend
# ----------------------------------------------------
monthly_stats = df.groupby('Order_Month').agg(
    total_orders=('Is_Delayed', 'count'),
    delayed_orders=('Is_Delayed', 'sum')
).reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly_stats['Order_Month'], monthly_stats['total_orders'], marker='o', linewidth=2.5, color='#2980b9', label='Total Orders')
plt.plot(monthly_stats['Order_Month'], monthly_stats['delayed_orders'], marker='s', linewidth=2.5, color='#d35400', label='Delayed Orders')
plt.title('Monthly Order Volume & Delay Trend', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month (1=Jan to 12=Dec)', fontsize=11)
plt.ylabel('Number of Orders', fontsize=11)
plt.xticks(range(1, 13))
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\4_linechart_monthly_trend.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Plot 5: Box Plot - Shipping Cost Distribution by Delay
# ----------------------------------------------------
plt.figure(figsize=(7, 5))
data_to_plot = [df[df['Is_Delayed'] == 0]['Shipping Cost'], df[df['Is_Delayed'] == 1]['Shipping Cost']]
plt.boxplot(data_to_plot, labels=['On-Time (0)', 'Delayed (1)'], patch_artist=True,
            boxprops=dict(facecolor='#8e44ad', color='black'),
            medianprops=dict(color='yellow', linewidth=2))
plt.title('Shipping Cost Distribution by Delay Status', fontsize=14, fontweight='bold', pad=15)
plt.ylabel('Shipping Cost ($)', fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\5_boxplot_shipping_cost.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Plot 6: Pie Chart - Overall Target Class Proportion
# ----------------------------------------------------
plt.figure(figsize=(6, 6))
counts = df['Is_Delayed'].value_counts()
labels = ['On-Time (0)', 'Delayed (1)']
colors = ['#2ecc71', '#e74c3c']
explode = (0.05, 0)
plt.pie(counts, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors, explode=explode, shadow=True, textprops={'fontsize': 12, 'weight': 'bold'})
plt.title('Target Variable Breakdown (Is_Delayed)', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\6_piechart_target_distribution.png", dpi=300)
plt.close()

print("All 6 Matplotlib charts generated and saved successfully in images/ directory!")

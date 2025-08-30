import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# === Load and Preprocess Dataset ===
df = pd.read_excel("P1.xlsx")  # Your input file

# Standardize columns
df.columns = df.columns.str.strip()

# 1. Remove duplicate rows
df = df.drop_duplicates()

# 2. Replace undefined-like values with NaN
undefined_values = ['?', 'NA', 'N/A', 'undefined', 'Unknown', '', 'null']
df.replace(undefined_values, pd.NA, inplace=True)

# 3. Drop rows with missing important data
df = df.dropna(subset=['Age', 'Gender', 'First Name', 'Country'])

# 4. Convert Age to numeric
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df = df.dropna(subset=['Age'])

# 5. Create full name column
df['Full Name'] = df['First Name'].astype(str) + ' ' + df['Last Name'].astype(str)

# 6. Create age group
df['Age Group'] = pd.cut(df['Age'], bins=[0, 12, 18, 35, 50, 100],
                         labels=['Child', 'Teen', 'Young Adult', 'Adult', 'Senior'])

# === Tabular Summaries ===
gender_table = df['Gender'].value_counts().to_frame(name='Count')
age_group_table = df['Age Group'].value_counts().to_frame(name='Count')
country_table = df['Country'].value_counts().to_frame(name='Count')
top_names = df[['Full Name', 'Age']].dropna().nlargest(20, 'Age')

# === Plot Setup ===
sns.set(style='darkgrid')
plt.style.use('dark_background')

fig, axes = plt.subplots(3, 3, figsize=(18, 12), facecolor='black')
fig.suptitle("Custom Excel Data Visual Analysis", fontsize=18, color='white')

text_color = 'white'
axes = axes.flatten()

# Plot 1: Age vs Full Name (Top 20)
sns.barplot(data=top_names, x='Age', y='Full Name', palette='magma', ax=axes[0])
axes[0].set_title("Top 20 Age by Full Name", color=text_color)

# Plot 2: Gender Distribution
sns.countplot(data=df, x='Gender', palette='Set2', ax=axes[1])
axes[1].set_title("Gender Distribution", color=text_color)

# Plot 3: Age Distribution
sns.histplot(data=df, x='Age', bins=30, kde=True, color='cyan', ax=axes[2])
axes[2].set_title("Age Distribution", color=text_color)

# Plot 4: Age Distribution by Gender
sns.histplot(data=df, x='Age', hue='Gender', kde=True, multiple='stack', ax=axes[3])
axes[3].set_title("Age by Gender", color=text_color)

# Plot 5: Country-wise Count (Top 10)
top_countries = df['Country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis', ax=axes[4])
axes[4].set_title("Top 10 Countries by Count", color=text_color)

# Plot 6: Age Group Distribution
sns.countplot(data=df, x='Age Group', palette='coolwarm', ax=axes[5])
axes[5].set_title("Age Group Distribution", color=text_color)

# Plot 7: Age vs Gender Boxplot
sns.boxplot(data=df, x='Gender', y='Age', palette='Accent', ax=axes[6])
axes[6].set_title("Age Boxplot by Gender", color=text_color)

# Empty plots
axes[7].axis('off')
axes[8].axis('off')

# Apply dark styling to all plots
for ax in axes:
    ax.set_facecolor('black')
    ax.tick_params(colors='white')
    ax.yaxis.label.set_color('white')
    ax.xaxis.label.set_color('white')
    ax.title.set_color('white')
    if ax.get_legend():
        for text in ax.get_legend().get_texts():
            text.set_color('white')
    ax.tick_params(axis='x', rotation=30)

# Save the combined image
plt.tight_layout(rect=[0, 0, 1, 0.95], h_pad=4, w_pad=3)
plt.savefig("excel_data_analysis.png", dpi=300, facecolor='black')
plt.show()

# === Save All Outputs to Mehran.xlsx ===
with pd.ExcelWriter("Mehran.xlsx") as writer:
    df.to_excel(writer, sheet_name="Cleaned Data", index=False)
    gender_table.to_excel(writer, sheet_name="Gender Count")
    age_group_table.to_excel(writer, sheet_name="Age Groups")
    country_table.to_excel(writer, sheet_name="Country Count")
    top_names.to_excel(writer, sheet_name="Top 20 Ages")


print("\n✅ Visualization image saved as 'excel_data_analysis.png'")
print("✅ All tabular outputs saved as 'Mehran.xlsx'")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the data
dataset = pd.read_csv('data_by_year/all_years_combined.csv')


dataset=dataset[dataset['year']>=2004]
selected_universities = ['University of Warsaw', 'Jagiellonian University']
# Score components to plot
score_components = ['Alumni', 'Award', 'HiCi', 'N&S', 'PUB', 'PCP']

#################################################################
# Position of selected universities over time
#################################################################

df = dataset.copy()
# Selected universities list

# Filter data for selected universities
selected_data = df[df['name'].isin(selected_universities)].copy()

# Create the plot
plt.figure(figsize=(7, 5))

# Plot each university's ranking over time
for i, university in enumerate(selected_universities):
    uni_data = selected_data[selected_data['name'] == university]
    if not uni_data.empty:
        plt.plot(uni_data['year'], uni_data['rank'], 
                marker='o', linewidth=2, markersize=4,
                label=university)


title = 'University of Warsaw and Jagiellonian University Rankings Over Time'


plt.title(title, fontsize=12, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Ranking Position', fontsize=12)
plt.grid(True, alpha=0.3)

# Invert y-axis (lower rank number = better position)
plt.gca().invert_yaxis()

# Customize legend
plt.legend(loc='lower left', fontsize=14)

# Adjust layout to prevent legend cutoff
plt.tight_layout()


#################################################################
# Individual score components for selected universities
#################################################################

# Filter data for selected universities
selected_data = df[df['name'].isin(selected_universities)].copy()



# Create subplots for each score component
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()

for idx, component in enumerate(score_components):
    for university in selected_universities:
        uni_data = selected_data[selected_data['name'] == university]
        if not uni_data.empty:
            axes[idx].plot(uni_data['year'], uni_data[component],
                          marker='o', linewidth=2, markersize=4,
                          label=university)

    axes[idx].set_title(f'{component} Score Over Time', fontsize=12, fontweight='bold')
    axes[idx].set_xlabel('Year', fontsize=10)
    axes[idx].set_ylabel(f'{component} Score', fontsize=10)
    axes[idx].grid(True, alpha=0.3)
    axes[idx].legend(fontsize=10)

plt.tight_layout()


#################################################################
# Individual score component ranks for selected universities
#################################################################

# Calculate ranks for each score component year by year
df_ranks = dataset.copy()

for component in score_components:
    df_ranks[f'{component}_rank'] = df_ranks.groupby('year')[component].rank(method='min', ascending=False).astype(int)

# Filter data for selected universities
selected_data_ranks = df_ranks[df_ranks['name'].isin(selected_universities)].copy()

# Create subplots for each score component rank
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()

for idx, component in enumerate(score_components):
    rank_col = f'{component}_rank'
    for university in selected_universities:
        uni_data = selected_data_ranks[selected_data_ranks['name'] == university]
        if not uni_data.empty:
            axes[idx].plot(uni_data['year'], uni_data[rank_col],
                          marker='o', linewidth=2, markersize=4,
                          label=university)

    axes[idx].set_title(f'{component} Rank Over Time', fontsize=12, fontweight='bold')
    axes[idx].set_xlabel('Year', fontsize=10)
    axes[idx].set_ylabel(f'{component} Rank', fontsize=10)
    axes[idx].grid(True, alpha=0.3)
    axes[idx].legend(fontsize=10)
    # Invert y-axis (lower rank number = better position)
    axes[idx].invert_yaxis()

plt.tight_layout()


#################################################################
# Score of selected universities over time
#################################################################

# Filter data for selected universities
selected_data = df[df['name'].isin(selected_universities)].copy()

# Create the plot
plt.figure(figsize=(7, 5))

# Plot each university's ranking over time
for i, university in enumerate(selected_universities):
    uni_data = selected_data[selected_data['name'] == university]
    if not uni_data.empty:
        plt.plot(uni_data['year'], uni_data['total_score'], 
                marker='o', linewidth=2, markersize=4,
                label=university)


title = 'University of Warsaw and Jagiellonian University Score Over Time'


plt.title(title, fontsize=12, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Total Score', fontsize=12)
plt.grid(True, alpha=0.3)

# Customize legend
plt.legend(loc='lower left', fontsize=14)

# Adjust layout to prevent legend cutoff
plt.tight_layout()


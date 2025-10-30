import matplotlib.pyplot as plt
import numpy as np

# Models present in both
models = ["Informer", "LSTM", "Transformer"]

# Research paper results
mse_paper = [0.098, 0.114, 0.092]
mae_paper = [0.247, 0.272, 0.246]

# Your experiment results
mse_exp = [0.025, 0.023, 0.002]
mae_exp = [0.127, 0.123, 0.038]

x = np.arange(len(models))
width = 0.18

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(9, 6))

# Plotting
rects1 = ax.bar(x - width, mse_paper, width, label='MSE (Paper)', color='#4F8DFD')
rects2 = ax.bar(x, mse_exp, width, label='MSE (Kirtan"s Experiment)', color='#1DE9B6')
rects3 = ax.bar(x + width, mae_paper, width, label='MAE (Paper)', color='#FF6F61')
rects4 = ax.bar(x + 2*width, mae_exp, width, label='MAE (Kirtan"s Experiment)', color='#FFD600')

# Labels and ticks
ax.set_ylabel('Score')
ax.set_title('Model Comparison: Research Paper vs Your Experiment', fontsize=14, fontweight='bold')
ax.set_xticks(x + width / 2)
ax.set_xticklabels(models, fontsize=12)
ax.legend(loc='upper right', fontsize=10)
ax.grid(axis='y', linestyle=':', alpha=0.5)

# Annotate bars
for rects in [rects1, rects2, rects3, rects4]:
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.3f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 4),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show()
